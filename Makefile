PYTHON ?= python

.PHONY: bootstrap hydrate validate render test site site-test radar-dry-run indexnow all

bootstrap:
	$(PYTHON) scripts/bootstrap_from_research.py

hydrate:
	$(PYTHON) scripts/hydrate_arxiv.py

validate:
	$(PYTHON) scripts/validate.py

render:
	$(PYTHON) scripts/render_readme.py

test:
	$(PYTHON) scripts/test_pipeline.py

site:
	$(PYTHON) scripts/build_site.py

site-test:
	$(PYTHON) scripts/test_site.py

radar-dry-run:
	$(PYTHON) scripts/arxiv_radar.py --dry-run

indexnow:
	$(PYTHON) scripts/indexnow.py --origin https://mmac-framework.github.io/Awesome-MLLM-MSA

all: bootstrap hydrate render validate test site site-test
