# soul-stores-business-intelligence
A modular Business Intelligence dashboard built with Python, Plotly Dash, and Pandas for Soul Stores. Provides interactive sales analytics, marketing performance tracking, brand and category insights, website funnel analysis, inventory intelligence, KPI monitoring, and executive reporting.

# Soul Stores – Business Intelligence Dashboard

An interactive Business Intelligence and Analytics Dashboard built using Python, Plotly Dash, and Pandas to monitor business performance, analyze sales, evaluate marketing effectiveness, and support data-driven decision-making.

## Project Overview

Soul Stores BI is a modular analytics solution designed to provide a centralized view of business performance across multiple brands, marketing channels, product categories, and operational areas.

The dashboard transforms business data into meaningful KPIs, interactive visualizations, performance reports, and actionable insights.

This project is developed as a portfolio prototype. Sample data is simulated and must be replaced with validated business data before being used for actual business reporting.

## Business Objectives

- Monitor overall business performance.
- Track sales and revenue trends.
- Analyze marketing campaign performance.
- Evaluate advertising efficiency and ROAS.
- Compare brand-wise and category-wise performance.
- Understand customer behavior and retention.
- Monitor inventory and product performance.
- Support executive-level decision-making.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming |
| Plotly Dash | Interactive dashboard |
| Pandas | Data processing |
| NumPy | Numerical analysis |
| Plotly | Data visualization |
| SQLite | Local data storage |
| CSS | Dashboard styling |
| Pytest | Testing |

## Dashboard Modules

The planned analytics platform includes:

1. Executive Business Intelligence Dashboard
2. Daily & Weekly Blended ROAS
3. Meta & Google Ads Performance
4. Brand-Wise Sales Analysis
5. Category & Product Performance
6. Website Conversion Funnel
7. Customer Segmentation & Retention
8. Inventory & Size Intelligence
9. Creative & Influencer Analysis
10. Black Friday Campaign Analysis

Note: The current prototype implements the executive dashboard foundation. The remaining modules are planned development areas and are not yet fully implemented.

## Business Planning Assumptions

| Metric | Illustrative Value |
|---|---:|
| Annual Net Sales | ₹50 Crore |
| Planning Range | ₹45–55 Crore |
| Gross Margin | 47% |
| Financial Year | FY 2025–26 |
| Reporting Currency | INR |
| Timezone | Asia/Kolkata |

All figures above are illustrative planning assumptions, not verified company financial results.

## Marketing Channels

- Instagram
- Facebook Ads
- Google Ads
- Website / E-commerce
- Offline Retail
- Influencer Marketing
- WhatsApp Marketing

## Project Features

- Interactive executive dashboard
- KPI monitoring
- Date and business filters
- Sales and performance visualizations
- Brand and category analysis foundation
- Marketing insights foundation
- Reporting and PDF export foundation
- Modular project architecture
- Synthetic sample data
- Unit tests

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/soul-stores-business-intelligence.git
```

### 2. Open the project folder

```bash
cd soul-stores-business-intelligence
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

Activate it:

Windows:

```bash
.venv\Scripts\activate
```

macOS / Linux:

```bash
source .venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the dashboard

```bash
python app.py
```

Open the local address shown in your terminal, usually:

```text
http://127.0.0.1:8050
```

## Project Structure

```text
soul-stores-business-intelligence/
│
├── app.py
├── config.py
├── requirements.txt
├── README.md
├── .env.example
├── .gitignore
│
├── assets/
│   └── style.css
│
├── components/
│   ├── layout.py
│   └── charts.py
│
├── core/
│   ├── data_loader.py
│   ├── filters.py
│   ├── kpi_engine.py
│   └── sample_data.py
│
├── services/
│   ├── insights.py
│   └── exports.py
│
├── docs/
│   ├── PRESENTATION_PITCH.md
│   └── GITHUB_SETUP.md
│
├── tests/
│   └── test_kpis.py
│
└── .github/
    └── workflows/
        └── tests.yml
```

## Data Sources & Integration Roadmap

Future integration possibilities include:

- POS and retail billing systems
- E-commerce platforms
- Meta Ads
- Google Ads
- Google Analytics 4
- CRM platforms
- Inventory management systems
- Excel and CSV reporting files

These integrations are planned possibilities, not active live connections in the current prototype.

## Data Privacy & Security

- Do not commit passwords, API keys, tokens, or confidential business information.
- Use environment variables for credentials.
- Replace simulated data only with authorized and validated business data.
- Review data access permissions before deploying the dashboard.

## Testing

Run the unit tests:

```bash
pytest
```

## Development Roadmap

- [x] Project architecture
- [x] Executive dashboard foundation
- [x] KPI calculation foundation
- [x] Interactive charts and filters
- [x] Sample data
- [x] Basic testing
- [ ] Complete marketing analytics
- [ ] Complete brand-wise analytics
- [ ] Customer retention analytics
- [ ] Inventory intelligence
- [ ] Live API integrations
- [ ] Production deployment

## Project Credits

Developed as a Business Intelligence and Data Analytics portfolio project by **P&R IntelliDash**.

Focus Areas:
Business Intelligence | Data Analytics | Marketing Analytics | Retail Analytics | Decision Support Systems

---

**Disclaimer:** This repository contains a prototype using simulated data. It is not an official financial reporting system for Soul Stores.
