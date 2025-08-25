# Bug Bounties Tool – `bbtool`

A lightweight, defensively-safe bug bounty helper that automates **recon + basic vulnerability checks** and produces a clean **HTML/JSON report**.

> Designed for educational and ethical testing on targets you are authorized to assess.

## Features
- Domain-scoped crawler (respects max pages & depth).
- Concurrent HTTP fetching with timeouts & retries.
- Checks:
  - Security headers (HSTS, CSP, XFO, XCTO, Referrer-Policy)
  - TLS/HTTPS usage
  - Robots.txt review & sensitive paths
  - Directory listing detection
  - Exposed files: `.env`, `.git/HEAD`, `/.git/config`, `/server-status`, `/phpinfo.php`
  - Missing/weak cache controls on sensitive pages
  - Reflected XSS heuristic (non-executing probe & reflection check)
  - SQLi error-based heuristic (DB error fingerprints)
  - Open redirect heuristic (`next`, `redirect`, `url` params)
- De-duplicated findings with evidence.
- Outputs: `report.json` + `report.html`.
- Optimized for **time & memory** (thread pool, bounded queue, streaming).

## Quick Start
```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

python bbtool.py --url https://example.com --max-pages 150 --depth 2 --threads 20   --include-subdomains   --report-prefix example_run
```
Reports will be saved as `example_run.report.json` and `example_run.report.html`.

## Ethics & Safety
- Only test systems you **explicitly** have permission to test.
- The tool uses **benign heuristics** (no destructive payloads).
- Respect robots and rate limits (`--delay`), and set a sensible `--threads`.

## Typical Workflow (Bug Bounty)
1. **Scope**: Read program policy (in-scope domains, rules).
2. **Recon**: Use `bbtool` to crawl and identify low-hanging fruit.
3. **Manual validation**: Confirm each issue by hand and capture screenshots.
4. **Write-up**: Use the auto-generated evidence snippets + templates in `templates/`.
5. **Submit**: Report via HackerOne/Bugcrowd/OpenBugBounty portals.

## Report Templates
See `templates/report_template.md` for a copy-ready structure with placeholders.

## Notes on Time & Memory
- Concurrency via `ThreadPoolExecutor` with bounded `queue` of URLs.
- Request timeouts and retry caps to avoid hangs.
- Content is processed in-stream; bodies truncated for heuristics.
- De-duplication of findings keeps report size small.

## Legal Notice
For **authorized security testing and education only**. You are responsible for how you use this tool.
