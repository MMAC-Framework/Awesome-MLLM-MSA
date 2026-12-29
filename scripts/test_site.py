#!/usr/bin/env python3
"""Audit the generated static site for SEO, crawlability, and link integrity."""

from __future__ import annotations

import json
import re
import sys
import unittest
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_site

SITE = ROOT / "_site"
BASE_PATH = build_site.BASE_PATH
ORIGIN = build_site.SITE_ORIGIN
EXCLUDED_IDS = {"tie2026", "msmsasm"}


class PageParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.title = ""
        self.in_title = False
        self.h1_count = 0
        self.meta = {}
        self.canonical = ""
        self.alternate_feeds: list[str] = []
        self.images: list[dict[str, str]] = []
        self.links: list[str] = []
        self.ids: set[str] = set()
        self.schema_blocks: list[str] = []
        self.in_json_ld = False
        self.json_buffer: list[str] = []
        self.html_lang = ""
        self.has_viewport = False
        self.has_main = False
        self.visible_text: list[str] = []
        self.in_script = False
        self.in_style = False

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        values = dict(attrs)
        if tag == "html":
            self.html_lang = values.get("lang") or ""
        elif tag == "title":
            self.in_title = True
        elif tag == "h1":
            self.h1_count += 1
        elif tag == "meta":
            name = (values.get("name") or values.get("property") or "").lower()
            if name:
                self.meta[name] = values.get("content") or ""
            if name == "viewport":
                self.has_viewport = True
        elif tag == "link":
            rel = (values.get("rel") or "").lower()
            if rel == "canonical":
                self.canonical = values.get("href") or ""
            elif rel == "alternate" and "atom+xml" in (values.get("type") or "").lower():
                self.alternate_feeds.append(values.get("href") or "")
        elif tag == "img":
            self.images.append(values)
        elif tag == "a":
            if values.get("href"):
                self.links.append(values["href"])
        elif tag == "main":
            self.has_main = True
        elif tag == "script":
            self.in_script = True
            if (values.get("type") or "").lower() == "application/ld+json":
                self.in_json_ld = True
                self.json_buffer = []
        elif tag == "style":
            self.in_style = True
        identifier = values.get("id")
        if identifier:
            self.ids.add(identifier)

    def handle_endtag(self, tag: str) -> None:
        if tag == "title":
            self.in_title = False
        elif tag == "script":
            if self.in_json_ld:
                self.schema_blocks.append("".join(self.json_buffer).strip())
                self.in_json_ld = False
            self.in_script = False
        elif tag == "style":
            self.in_style = False

    def handle_data(self, data: str) -> None:
        if self.in_title:
            self.title += data
        if self.in_json_ld:
            self.json_buffer.append(data)
        if not self.in_script and not self.in_style:
            self.visible_text.append(data)


def parse_page(path: Path) -> PageParser:
    parser = PageParser()
    parser.feed(path.read_text(encoding="utf-8"))
    return parser


def public_path_for_file(path: Path) -> str:
    relative = path.relative_to(SITE).as_posix()
    if relative == "index.html":
        return BASE_PATH + "/"
    if relative == "404.html":
        return BASE_PATH + "/404.html"
    if relative.endswith("/index.html"):
        return BASE_PATH + "/" + relative[: -len("index.html")]
    return BASE_PATH + "/" + relative


def target_file(url_path: str) -> Path | None:
    if not url_path.startswith(BASE_PATH):
        return None
    relative = url_path[len(BASE_PATH):].lstrip("/")
    if not relative:
        return SITE / "index.html"
    candidate = SITE / relative
    if candidate.is_dir() or relative.endswith("/"):
        return candidate / "index.html"
    return candidate


class StaticSiteTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        build_site.OUT = SITE
        build_site.build()
        html_files = [
            path for path in SITE.rglob("*.html")
            if not (path.name.startswith("google") and path.name.endswith(".html"))
        ]
        cls.pages = {public_path_for_file(path): parse_page(path) for path in html_files}

    def test_page_count_and_html_inventory(self) -> None:
        self.assertEqual(len(self.pages), 137)
        self.assertIn(BASE_PATH + "/", self.pages)
        self.assertIn(BASE_PATH + "/papers/", self.pages)
        self.assertIn(BASE_PATH + "/404.html", self.pages)
        self.assertEqual(sum(1 for path in self.pages if path.startswith(BASE_PATH + "/papers/") and path != BASE_PATH + "/papers/"), 107)

    def test_each_page_has_core_seo_fields(self) -> None:
        titles = set()
        descriptions = set()
        for path, page in self.pages.items():
            with self.subTest(path=path):
                self.assertEqual(page.html_lang, "zh-Hans" if path == BASE_PATH + "/zh/" else "en")
                self.assertTrue(page.has_viewport)
                self.assertTrue(page.has_main)
                self.assertEqual(page.h1_count, 1)
                self.assertTrue(page.title.strip())
                self.assertNotIn(page.title, titles)
                titles.add(page.title)
                description = page.meta.get("description", "")
                self.assertTrue(description)
                self.assertLessEqual(len(description), 160)
                self.assertNotIn(description, descriptions)
                descriptions.add(description)
                self.assertTrue(page.canonical.startswith(ORIGIN + BASE_PATH))
                self.assertEqual(urlparse(page.canonical).path, path)
                robots = page.meta.get("robots", "")
                self.assertNotIn("noindex", robots.casefold())
                self.assertNotIn("nofollow", robots.casefold())
                self.assertTrue(page.meta.get("og:title"))
                self.assertTrue(page.meta.get("og:description"))
                self.assertTrue(page.meta.get("og:image"))
                self.assertTrue(page.meta.get("twitter:card"))

    def test_images_have_alt_and_layout_dimensions(self) -> None:
        for path, page in self.pages.items():
            for image in page.images:
                with self.subTest(path=path, image=image.get("src")):
                    self.assertTrue(image.get("alt", "").strip())
                    self.assertTrue(image.get("width", "").isdigit())
                    self.assertTrue(image.get("height", "").isdigit())
                    src = image.get("src", "")
                    target = target_file(urlparse(src).path)
                    self.assertIsNotNone(target)
                    self.assertTrue(target.exists())
                    if target.suffix.casefold() not in {".svg", ".png"}:
                        self.assertEqual(target.suffix.casefold(), ".webp")

    def test_public_aplus_contributor_identity(self) -> None:
        site_text = "\n".join(
            path.read_text(encoding="utf-8") for path in SITE.rglob("*.html")
        )
        self.assertIn("Aplus 云组会", site_text)
        self.assertNotIn("".join(("J", "yun")), site_text)
        self.assertNotIn("".join(("j", "yun", "39")), site_text)
        self.assertIn("Contributor #1", site_text)
        self.assertIn("primary submitter", site_text)

    def test_cookie_free_impact_tracker_is_on_every_page(self) -> None:
        tracker = "https://eminder.yunchengai.site/api/impact/tracker.js?site=awesome-mllm-msa"
        for path in self.pages:
            target = target_file(path)
            self.assertIsNotNone(target)
            self.assertIn(tracker, target.read_text(encoding="utf-8"), path)

    def test_github_star_cta_is_on_every_page(self) -> None:
        for path, page in self.pages.items():
            star_links = [
                link for link in page.links
                if link.startswith("https://github.com/MMAC-Framework/Awesome-MLLM-MSA")
                and "#start-of-content" in link
            ]
            with self.subTest(path=path):
                self.assertGreaterEqual(len(star_links), 2)

    def test_internal_links_and_fragments_resolve(self) -> None:
        all_ids = {path: page.ids for path, page in self.pages.items()}
        for path, page in self.pages.items():
            for link in page.links:
                href = link.strip()
                self.assertNotEqual(href, "#")
                parsed = urlparse(href)
                if parsed.scheme in {"http", "https"}:
                    continue
                if parsed.scheme in {"mailto", "tel"}:
                    continue
                if not parsed.path:
                    self.assertIn(parsed.fragment, all_ids[path])
                    continue
                target = target_file(parsed.path)
                with self.subTest(path=path, link=href):
                    self.assertIsNotNone(target)
                    self.assertTrue(target.exists(), f"Missing target for {href}")
                    if parsed.fragment:
                        target_public = public_path_for_file(target)
                        self.assertIn(target_public, all_ids)
                        self.assertIn(parsed.fragment, all_ids[target_public])

    def test_no_orphan_pages(self) -> None:
        sitemap_paths = set(self.sitemap_paths())
        inbound = {path: set() for path in sitemap_paths}
        for source, page in self.pages.items():
            for href in page.links:
                parsed = urlparse(href)
                if parsed.scheme or not parsed.path:
                    continue
                target_path = parsed.path
                if target_path in inbound and target_path != source:
                    inbound[target_path].add(source)
        for path in sorted(sitemap_paths - {BASE_PATH + "/"}):
            self.assertTrue(inbound[path], f"Orphan page: {path}")

    def sitemap_paths(self) -> list[str]:
        tree = ET.parse(SITE / "sitemap.xml")
        return [urlparse(element.text or "").path for element in tree.findall("{http://www.sitemaps.org/schemas/sitemap/0.9}url/{http://www.sitemaps.org/schemas/sitemap/0.9}loc")]

    def test_sitemap_and_robots(self) -> None:
        locs = self.sitemap_paths()
        self.assertEqual(len(locs), 136)
        self.assertEqual(len(locs), len(set(locs)))
        expected = set(self.pages) - {BASE_PATH + "/404.html"}
        self.assertEqual(set(locs), expected)
        robots = (SITE / "robots.txt").read_text(encoding="utf-8")
        self.assertIn("User-agent: Googlebot", robots)
        self.assertIn("Allow: /", robots)
        self.assertIn(f"Sitemap: {ORIGIN}{BASE_PATH}/sitemap.xml", robots)
        self.assertIn(f"Sitemap: {ORIGIN}{BASE_PATH}/sitemap-index.xml", robots)
        self.assertNotIn("Disallow: /", robots)
        index_tree = ET.parse(SITE / "sitemap-index.xml")
        child_urls = index_tree.findall("{http://www.sitemaps.org/schemas/sitemap/0.9}sitemap/{http://www.sitemaps.org/schemas/sitemap/0.9}loc")
        self.assertEqual([element.text for element in child_urls], [f"{ORIGIN}{BASE_PATH}/sitemap.xml"])

    def test_structured_data(self) -> None:
        for path, page in self.pages.items():
            self.assertEqual(len(page.schema_blocks), 1)
            payload = json.loads(page.schema_blocks[0])
            self.assertEqual(payload["@context"], "https://schema.org")
            types = {node.get("@type") for node in payload["@graph"]}
            self.assertIn("Organization", types)
            self.assertIn("WebSite", types)
            if path != BASE_PATH + "/":
                self.assertIn("BreadcrumbList", types)
        faq_pages = {
            BASE_PATH + "/": build_site.FAQS,
            BASE_PATH + "/leaderboards/": build_site.LEADERBOARD_FAQS,
            BASE_PATH + "/protocols/": build_site.PROTOCOL_FAQS,
            BASE_PATH + "/datasets/": build_site.DATASET_FAQS,
        }
        faq_pages.update({
            BASE_PATH + guide["path"]: guide_faqs
            for guide in build_site.GUIDE_DEFINITIONS
            if (guide_faqs := build_site.GUIDE_FAQS.get(guide["path"]))
        })
        for path, expected_faqs in faq_pages.items():
            with self.subTest(path=path, schema="FAQPage"):
                payload = json.loads(self.pages[path].schema_blocks[0])
                self.assertIn("FAQPage", {node.get("@type") for node in payload["@graph"]})
                faq = next(node for node in payload["@graph"] if node.get("@type") == "FAQPage")
                self.assertEqual(len(faq["mainEntity"]), len(expected_faqs))
                source_html = target_file(path).read_text(encoding="utf-8")
                for item in expected_faqs:
                    self.assertIn(f'<summary>{item["question"]}</summary>', source_html)

    def test_collection_entries_resolve_to_rendered_items(self) -> None:
        boards = build_site.read_json("data/leaderboards.json")
        expected = {
            "/code/": sum(bool(p.get("code_url")) for p in build_site.read_json("data/papers.json")),
            "/datasets/": len(build_site.read_json("data/datasets.json")),
            "/leaderboards/": len(boards["leaderboards"]) + len(boards["missing_modality_intramodal"]),
            "/papers/": len(build_site.read_json("data/papers.json")),
        }
        for category in build_site.CATEGORY_META.values():
            relative = f"/categories/{category['slug']}/"
            expected[relative] = sum(
                link.startswith(BASE_PATH + "/papers/") and link.endswith("/") and link != BASE_PATH + "/papers/"
                for link in self.pages[BASE_PATH + relative].links
            )
        for relative, count in expected.items():
            path = BASE_PATH + relative
            page = self.pages[path]
            graph = json.loads(page.schema_blocks[0])["@graph"]
            entity = next(node["mainEntity"] for node in graph if node["@type"] == "CollectionPage")
            items = entity["itemListElement"]
            self.assertEqual(entity["numberOfItems"], count, path)
            self.assertEqual(len(items), count, path)
            self.assertEqual(len({item["url"] for item in items}), count, path)
            for position, item in enumerate(items, 1):
                self.assertEqual(item["position"], position)
                self.assertTrue(item["name"].strip())
                url = urlparse(item["url"])
                self.assertIn(url.path, self.pages)
                self.assertEqual(item["url"].split("#")[0], self.pages[url.path].canonical)
                if url.fragment:
                    self.assertEqual(url.path, path)
                    self.assertIn(url.fragment, page.ids)
                else:
                    self.assertIn(url.path, page.links)

    def test_resource_links_and_downloads_match_the_public_index(self) -> None:
        records = build_site.read_json("data/papers.json")
        code_page = self.pages[BASE_PATH + "/code/"]
        for paper in records:
            if paper.get("code_url"):
                self.assertIn(paper["code_url"], code_page.links)
                self.assertIn(BASE_PATH + "/papers/" + paper["id"] + "/", code_page.links)
        downloads = self.pages[BASE_PATH + "/downloads/"]
        graph = json.loads(downloads.schema_blocks[0])["@graph"]
        dataset = next(node for node in graph if node["@type"] == "Dataset")
        self.assertEqual(len(dataset["distribution"]), 4)
        for item in dataset["distribution"]:
            path = urlparse(item["contentUrl"]).path
            self.assertIn(path, downloads.links)
            source = ROOT / ("bibtex" if path.endswith(".bib") else "data") / Path(path).name
            self.assertEqual(source.read_bytes(), target_file(path).read_bytes())
        for key in ("code", "zh", "downloads"):
            self.assertIn(self.pages[BASE_PATH + f"/{key}/"].canonical, (SITE / "llms.txt").read_text(encoding="utf-8"))
        zh = self.pages[BASE_PATH + "/zh/"]
        self.assertIn("https://arxiv.org/pdf/2209.02604#page=9", zh.links)
        self.assertIn("4,402", "".join(zh.visible_text))
        self.assertIn("4,403", "".join(zh.visible_text))

    def test_category_names_and_research_notes_are_visible(self) -> None:
        from html import unescape
        for category in build_site.CATEGORY_META.values():
            for path in ["/", "/papers/", "/search/"]:
                self.assertIn(category["short"], "".join(self.pages[BASE_PATH + path].visible_text))
            page = self.pages[BASE_PATH + f"/categories/{category['slug']}/"]
            self.assertIn(unescape(category["long"]), "".join(page.visible_text))

    def test_all_leaderboard_rows_link_to_sources(self) -> None:
        boards = build_site.read_json("data/leaderboards.json")
        html = target_file(BASE_PATH + "/leaderboards/").read_text(encoding="utf-8")
        rows = sum(len(b["rows"]) for b in boards["leaderboards"] + boards["missing_modality_intramodal"])
        self.assertEqual(html.count('<td class="source-cell"><a href="https://'), rows)
        self.assertIn('href="https://arxiv.org/abs/2612.29280v1">arXiv:2612.29280v1 Table 1</a>', html)
        self.assertIn('href="https://ieeexplore.ieee.org/document/11662382/"', html)

    def test_guide_citations_and_examples(self) -> None:
        index = (SITE / "llms.txt").read_text(encoding="utf-8")
        for guide in build_site.GUIDE_DEFINITIONS:
            page = self.pages[BASE_PATH + guide["path"]]
            self.assertIn(page.canonical, index)
            article = next(n for n in json.loads(page.schema_blocks[0])["@graph"] if n["@type"] == "Article")
            for source in article.get("citation", []):
                self.assertIn(source, page.links)

        mabsa = self.pages[BASE_PATH + "/guides/mabsa/"]
        self.assertIn("https://arxiv.org/pdf/2612.00684v1#page=11", mabsa.links)
        self.assertIn("Micro-F1", "".join(mabsa.visible_text))
        self.assertNotIn("aspect-category sentiment", "".join(mabsa.visible_text))
        cmu = self.pages[BASE_PATH + "/guides/cmu-mosi-mosei-benchmarks/"]
        self.assertIn("https://arxiv.org/pdf/2612.29280v1#page=6", cmu.links)
        boards = {b["id"]: b for b in build_site.read_json("data/leaderboards.json")["leaderboards"]}
        for name in ("cmu_mosi_unaligned", "cmu_mosei_unaligned"):
            metrics = next(r["metrics"] for r in boards[name]["rows"] if r["model"] == "HCG-MoE")
            for key in ("acc2_has0", "acc2_non0", "f1_has0", "f1_non0"):
                self.assertIn(f"{metrics[key]:.2f}", cmu.visible_text)

    def test_dataset_and_survey_pages_are_human_readable(self) -> None:
        dataset_html = target_file(BASE_PATH + "/datasets/").read_text(encoding="utf-8")
        survey_html = target_file(BASE_PATH + "/surveys/").read_text(encoding="utf-8")
        self.assertIsNone(re.search(r"(?i)(?:>\s*(?:null|none|n/a)\s*<)", dataset_html))
        self.assertIsNone(re.search(r"(?i)(?:>\s*(?:null|none|n/a)\s*<)", survey_html))
        self.assertIn("Official release not located", dataset_html)
        self.assertNotIn("**", survey_html)
        self.assertNotIn("`arXiv:", survey_html)

    def test_no_bare_metadata_placeholders_in_visible_text(self) -> None:
        placeholder = re.compile(r"(?i)(?<![\w-])(?:null|none|n/a)(?![\w-])")
        for path, page in self.pages.items():
            visible = " ".join(page.visible_text)
            with self.subTest(path=path, check="bare metadata placeholder"):
                self.assertIsNone(placeholder.search(visible))

    def test_leaderboards_render_seed_policy_and_semmsa_isolation_note(self) -> None:
        html = target_file(BASE_PATH + "/leaderboards/").read_text(encoding="utf-8")
        self.assertIn("1111, 1112, 1113", html)
        self.assertIn("best checkpoint per metric selected at missing rate 0.5", html)
        self.assertIn("<dt>Seeds</dt><dd>3 seeds</dd>", html)

    def test_surveys_render_exact_titles_and_secondary_sources(self) -> None:
        surveys = json.loads((ROOT / "data" / "surveys.json").read_text(encoding="utf-8"))
        by_id = {survey["id"]: survey for survey in surveys}
        self.assertEqual(by_id["survey-02"]["title"], "Large language models meet text-centric multimodal sentiment analysis: a survey")
        self.assertEqual(by_id["survey-10"]["title"], "A review of multimodal emotion recognition from datasets, preprocessing, features, and fusion methods")
        survey_html = target_file(BASE_PATH + "/surveys/").read_text(encoding="utf-8")
        self.assertIn("https://arxiv.org/abs/2406.08068", survey_html)
        self.assertIn("https://github.com/yuntaoshou/Awesome-Emotion-Reasoning", survey_html)
        self.assertIn("Additional sources:", survey_html)

    def test_search_index_and_exclusions(self) -> None:
        records = json.loads((SITE / "assets" / "search-index.json").read_text(encoding="utf-8"))
        self.assertEqual(len(records), 107)
        site_text = "\n".join(path.read_text(encoding="utf-8") for path in SITE.rglob("*.html")).casefold()
        for excluded in EXCLUDED_IDS:
            self.assertNotIn(excluded.casefold(), site_text)
        self.assertNotIn("multimodal social media sentiment analysis methods under small samples", site_text)
        self.assertNotIn("text-bounded incremental evidence migration", site_text)

    def test_feeds_and_web_assets(self) -> None:
        feed_url = ORIGIN + BASE_PATH + "/feed.xml"
        for path, page in self.pages.items():
            with self.subTest(path=path, asset="Atom feed discovery"):
                self.assertEqual(page.alternate_feeds, [feed_url])
        ET.parse(SITE / "feed.xml")
        self.assertTrue((SITE / "assets" / "style.css").stat().st_size < 30000)
        self.assertTrue((SITE / "assets" / "search.js").stat().st_size < 10000)
        self.assertGreater((SITE / "assets" / "taxonomy.webp").stat().st_size, 0)
        self.assertGreater((SITE / "assets" / "workflow.webp").stat().st_size, 0)
        self.assertTrue((SITE / "assets" / "social-preview.png").exists())
        self.assertTrue((SITE / "llms.txt").exists())
        verification = SITE / "googlef854b2e830983ba9.html"
        self.assertEqual(
            verification.read_text(encoding="utf-8").strip(),
            "google-site-verification: googlef854b2e830983ba9.html",
        )
        indexnow_keys = [path for path in SITE.glob("*.txt") if re.fullmatch(r"[A-Za-z0-9]{8,128}", path.stem)]
        self.assertEqual(len(indexnow_keys), 1)
        key = indexnow_keys[0]
        self.assertRegex(key.stem, r"^[A-Za-z0-9]{8,128}$")
        self.assertEqual(key.read_text(encoding="utf-8").strip(), key.stem)


if __name__ == "__main__":
    unittest.main(verbosity=2)
