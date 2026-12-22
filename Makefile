PYTHON ?= python

.PHONY: bootstrap hydrate validate render test site site-test radar-dry-run all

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

all: bootstrap hydrate render validate test site site-test
