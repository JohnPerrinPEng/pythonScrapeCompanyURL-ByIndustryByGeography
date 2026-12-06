# pythonScrapeCompanyURL-ByIndustryByGeography (archived, Nov 2023)

Python experiments to find company websites by industry/geography (Canadian mining): Google Custom Search API, googlesearch, Scrapy projects (`scraper/`, `testScrapy/`), Selenium, and a small Flask piece.

- Credentials: read from env vars `GOOGLE_API_KEY` and `GOOGLE_CSE_ID`. Never hard-code them; an earlier key was committed and is in git history.
- Setup: `py -3.12 -m venv .venv && .venv/Scripts/pip install pandas requests beautifulsoup4 google-api-python-client googlesearch-python backoff ratelimiter httpx scrapy selenium flask`
- Run: `.venv/Scripts/python test20231107-CleanVersion.py` (latest clean script); Scrapy: `cd scraper && ../.venv/Scripts/scrapy crawl <spider>`.
- Tests: none. Output CSVs are written next to the scripts.
