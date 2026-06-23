# ts2-proposal-creator

A lightweight Flask app for building branded client proposals as paginated,
print-ready HTML documents. Each proposal is a folder of HTML "partials" (one
per page) that share a common layout and a set of reusable CSS components, so a
new proposal is mostly content — the styling, pagination, and branding come for
free.

This is the **Lex Ops / Teams Squared** proposal toolkit. It ships with the
shared code, CSS design system, and branding assets, plus a single
`example-proposal` you can copy as a starting point. Real client proposals are
intentionally not included.

## How it works

- `app.py` — Flask app with a single route, `/<proposal_name>`, that renders a
  proposal by name.
- `constants.py` — maps each proposal name to its ordered list of page partials.
- `utils.py` — helpers that enumerate pages (with page numbers/totals) and build
  the title.
- `templates/layout.html` — the shared document shell that includes every page
  partial in order.
- `templates/<proposal>/partials/*.html` — the per-page content for a proposal.
- `static/css/*` — the design system: page/paper sizing, typography, components,
  tables, and per-page styles.
- `static/images/*` — branding assets (logos, backgrounds, delivery footprint).

To add a proposal: create `templates/<your-proposal>/partials/`, add page
partials, and register the ordered filenames in `constants.py`. Then visit
`/<your-proposal>`.

## Run locally

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate   |   macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

Then open <http://localhost:5000/example-proposal>.

## Exporting to PDF

The pages are sized to A4 (210mm × 297mm) via `static/css/paper.css`. Print to
PDF from the browser (or a headless renderer) at A4 with margins off and
background graphics on.

## Requirements

- Python 3.13 (see `.python-version`)
- Flask (see `requirements.txt`)
