# Soul Stores — Executive Business Intelligence Dashboard

![Python](https://img.shields.io/badge/Python-3.10%2B-blue) ![Dash](https://img.shields.io/badge/Dashboard-Plotly%20Dash-119DFF) ![Status](https://img.shields.io/badge/Status-Prototype-orange)

A modular Python Dash prototype for a multi-brand fashion retail BI system.

> **DEMO ENVIRONMENT — SIMULATED DATA — NOT ACTUAL BUSINESS RESULTS**

The default mode uses deterministic synthetic data. It does not connect to Soul Stores live
POS, ecommerce, Meta Ads, Google Ads, GA4, CRM or inventory accounts. Never present demo
figures as actual company performance.

## Project objective
Centralize sales, marketing, website, brand, category and inventory reporting in one
interactive management interface. The goal is to help management explore performance and
identify questions for deeper analysis.

## Current features
- Executive Overview with date, channel, brand and category filters.
- KPI cards: net revenue, orders, AOV, units sold, paid media spend and blended MER.
- Revenue trend, channel contribution and channel comparison.
- Platform spend versus platform-attributed revenue.
- Brand/category aggregate charts, website funnel and size-demand chart.
- Rule-based observations.
- PDF executive extract.
- Deterministic synthetic data for repeatable testing.
- Nine module roadmap placeholders; unfinished reports do not display fabricated results.

## Technology stack
| Technology | Purpose |
|---|---|
| Python | Application logic |
| Plotly Dash | Interactive web application |
| Dash Bootstrap Components | Responsive UI |
| Plotly | Charts |
| Pandas / NumPy | Data processing and sample data |
| OpenPyXL | Excel workbook support |
| ReportLab | PDF export |
| Pytest | Unit tests |

## Architecture
```text
Workbook / Sample Data
        |
 core/data_loader.py
        |
 core/filters.py + core/kpi_engine.py
        |
 components/layout.py + components/charts.py
        |
 app.py (Dash callbacks)
        |
 services/insight_service.py + services/export_service.py
```

## Repository structure
```text
soul-stores-bi/
├── app.py
├── config.py
├── requirements.txt
├── pytest.ini
├── .env.example
├── .gitignore
├── README.md
├── assets/style.css
├── core/{data_loader,filters,kpi_engine,sample_data}.py
├── components/{layout,charts}.py
├── services/{insight_service,export_service}.py
├── data/source/
├── data/processed/
├── docs/
└── tests/
```

## Quick start

### macOS / Linux
```bash
git clone https://github.com/YOUR-USERNAME/soul-stores-bi.git
cd soul-stores-bi
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
python app.py
```

### Windows PowerShell
```powershell
git clone https://github.com/YOUR-USERNAME/soul-stores-bi.git
cd soul-stores-bi
py -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
python app.py
```

Open http://127.0.0.1:8050. Stop with Ctrl+C.

## Configuration
| Variable | Default | Meaning |
|---|---|---|
| `SOUL_STORES_DATA_MODE` | `sample` | `sample` or `import` |
| `SOUL_STORES_WORKBOOK` | `data/source/...xlsx` | Workbook path |

The app reads environment variables directly; `.env.example` is a template and is not
automatically loaded.

## Workbook import contract
Import mode expects these exact sheet names and canonical columns:

| Sheet | Required columns |
|---|---|
| Daily Sales | date, channel, net_sales, orders, units |
| Ads Daily | date, platform, spend, attributed_revenue, clicks, impressions, conversions |
| Brand Sales | brand, net_sales, units, orders |
| Category Sales | category, net_sales, units |
| Website Funnel | month, sessions, product_views, add_to_cart, purchases |
| Inventory Size | category, size, units_sold, closing_stock |

The actual Soul Stores workbook schema has not been inspected in this build. Map its real
sheet names and headers before setting import mode. Customer Segments and other sheets can
be added to the adapter when the actual workbook is available.

```bash
# macOS/Linux
export SOUL_STORES_DATA_MODE=import
export SOUL_STORES_WORKBOOK="/absolute/path/to/workbook.xlsx"
python app.py
```
```powershell
# Windows
$env:SOUL_STORES_DATA_MODE="import"
$env:SOUL_STORES_WORKBOOK="C:\\data\\workbook.xlsx"
python app.py
```

## KPI definitions
| KPI | Formula | Notes |
|---|---|---|
| Net Revenue | Sum of Daily Sales.net_sales | Selected period |
| AOV | Net revenue / orders | Average order value |
| Platform ROAS | Platform attributed revenue / platform spend | Platform-reported attribution |
| Blended MER | Business net sales / paid media spend | Not profit |
| Website conversion | Purchases / sessions | Same period and grain required |
| Gross profit | Revenue - COGS | Unavailable until valid COGS exists |

ROAS and MER are not profit metrics. Platform-attributed revenue may overlap across
platforms and attribution windows. Do not treat it as incremental revenue without a
validated attribution methodology.

## Data grain and modelling
- Daily Sales: daily × channel.
- Ads Daily: daily × platform (campaign grain can be added).
- Brand Sales: aggregate brand summary.
- Category Sales: aggregate category summary.
- Website Funnel: monthly aggregate events.
- Inventory Size: category × size aggregates.

Do not join aggregate sheets to daily sales as if they were transaction facts: that can
duplicate revenue. Brand/category summaries are independent aggregate views.

## Testing
```bash
pytest
```

## Roadmap
- [x] Executive overview prototype and sample data.
- [x] Date/channel filtering and core KPI calculations.
- [x] PDF export foundation and rule-based insights.
- [x] Initial unit tests.
- [ ] Inspect and map actual Soul Stores workbook.
- [ ] Complete detailed Sales and Marketing modules.
- [ ] Complete Brand, Product, Website and Customer modules.
- [ ] Complete Inventory, Creative/Influencer and Black Friday modules.
- [ ] Add Excel multi-sheet export.
- [ ] Add approved POS, ecommerce, Meta, Google and GA4 integrations.
- [ ] Add authentication, roles, refresh monitoring and production deployment.

## Security
Never commit credentials, API tokens, private workbooks or personal customer data. Use a
private repository for proprietary work and least-privilege API access.

## Limitations
This is a prototype. Detailed module pages remain roadmap placeholders. Sample figures are
synthetic. Workbook import requires exact canonical columns. Store/location and live platform
integrations are not connected. Gross profit requires cost-of-goods data.

## Project attribution
Project: Soul Stores Executive BI. Technical implementation can be attributed to
P&R IntelliDash; update this section to match the GitHub repository owner and collaborators.
