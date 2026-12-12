# European Banking | Churn Intelligence

### Customer Segmentation & Churn Pattern Analytics in European Banking

A Data Analytics internship project completed under **Unified Mentor**, focused on understanding customer churn, identifying high-risk customer segments, and developing data-driven customer retention strategies.

## Live Dashboard

[Launch Interactive Streamlit Dashboard](https://banking-churn-intelligence-kk.streamlit.app/)

## Project Objectives

- Measure overall customer churn and retention rates.
- Identify high-risk customer segments.
- Compare churn patterns across France, Germany and Spain.
- Analyse demographic, financial and engagement characteristics.
- Investigate churn among high-value customers.
- Provide actionable recommendations for customer retention.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Data analysis and processing |
| Pandas | Data cleaning and manipulation |
| SQL | Customer segmentation and analytical queries |
| Jupyter Notebook | Exploratory Data Analysis |
| Plotly | Interactive data visualization |
| Streamlit | Dashboard development |
| Git & GitHub | Version control |
| Streamlit Community Cloud | Application deployment |

## Dataset Overview

The dataset was provided by Unified Mentor for internship analysis.

- Total customer records: 10,000
- Original attributes: 14
- Analytical attributes: 12
- Unique customer IDs: 10,000
- Duplicate customer IDs: 0
- Missing customer IDs: 0
- Countries: France, Germany and Spain
- Target variable: Exited

The original dataset is preserved locally. Customer names and IDs are excluded from the deployed analytical dataset.

Removal of direct identifiers does not guarantee anonymity. Dataset redistribution remains subject to the provider's authorization.

## Key Performance Indicators

| KPI | Result |
|---|---:|
| Total Customers | 10,000 |
| Churned Customers | 2,037 |
| Retained Customers | 7,963 |
| Overall Churn Rate | 20.37% |
| Customer Retention Rate | 79.63% |
| High-Value Customer Churn Rate | 24.19% |
| Engagement Drop Indicator | 12.58 percentage points |

## Key Analytical Findings

### Geographic Churn

| Country | Customers | Churned | Churn Rate |
|---|---:|---:|---:|
| France | 5,014 | 810 | 16.15% |
| Germany | 2,509 | 814 | 32.44% |
| Spain | 2,477 | 413 | 16.67% |

Germany recorded the highest observed churn rate, with a Geographic Risk Index of 1.59 relative to the overall dataset.

### Customer Engagement

- Active customer churn rate: 14.27%
- Inactive customer churn rate: 26.85%
- Inactive customers exhibit approximately 1.88 times the observed churn rate of active customers.

### Age-Based Segmentation

- Customers aged 46–60 recorded the highest observed age-group churn rate of 51.12%.
- Customers aged 30–45 contributed 46.93% of total churn cases.

### Product Usage

- Customers with two products recorded a churn rate of 7.58%.
- Customers with one product contributed 69.17% of total churn cases.
- Customers with four products recorded 100% observed churn, but this segment contains only 60 customers.

### High-Value Customers

- High-balance customers: 3,192
- Churned high-balance customers: 772
- High-value churn rate: 24.19%
- Balance associated with high-value churners: 110,923,435.39

Account balance is used as a financial exposure proxy, not actual revenue loss. The dataset does not establish the currency of these amounts.

## Dashboard Features

### 1. Overview
- Dynamic KPI cards
- Customer retention visualization
- Country-wise churn comparison
- Business insights
- Churned versus retained customer profiles

### 2. Geography & Demographics
- Country-wise churn analysis
- Geographic Risk Index
- Gender-based churn comparison
- Age-group segmentation
- Geography-age interaction heatmap

### 3. Segmentation & Engagement
- Tenure analysis
- Credit score segmentation
- Balance segmentation
- Active versus inactive customer analysis
- Product usage and credit card ownership analysis

### 4. High-Value Explorer
- High-balance customer analysis
- Financial exposure assessment
- Regional comparison
- Salary and balance churn patterns

### 5. Methodology
- KPI definitions
- Segmentation thresholds
- Analytical limitations
- Geographic summary CSV download

The dashboard supports interactive segment filters, dynamic KPI updates and reset functionality.

## Analytical Methodology

1. Data ingestion and validation
2. Data cleaning and preparation
3. Exploratory data analysis
4. Customer segmentation
5. SQL-based analytical queries
6. KPI calculation
7. Interactive visualization
8. Business recommendations
9. Dashboard deployment

SQL and Python churn results were cross-validated to ensure consistency.

## Business Recommendations

- Investigate service and engagement patterns in Germany.
- Test targeted engagement campaigns for inactive customers.
- Investigate retention opportunities among customers aged 46–60.
- Develop appropriate retention strategies for high-balance customers.
- Evaluate product usage patterns before designing retention campaigns.
- Consider both churn rates and segment sizes when prioritizing interventions.

## Project Documentation

- [Research Paper](docs/Banking_Research_Paper.pdf)
- [Executive Summary](docs/Banking_Executive_Summary.pdf)

The research paper is an internship research manuscript and does not claim formal journal publication or approval.

## Project Structure

```text
european-banking-churn-analytics/
├── .streamlit/
│   └── config.toml
├── data/
│   └── bank_anonymized.csv
├── docs/
│   ├── Banking_Research_Paper.pdf
│   └── Banking_Executive_Summary.pdf
├── .gitignore
├── EDA.ipynb
├── README.md
├── analysis.sql
├── analytics.py
├── app.py
├── requirements.txt
├── run_sql.py
└── validate.py
```

## Installation and Local Execution

Clone the repository:

```bash
git clone https://github.com/Kirtana27/european-banking-churn-analytics.git
cd european-banking-churn-analytics
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

Run the Streamlit application:

```bash
python -m streamlit run app.py
```

## Data Validation and SQL Analysis

Run the validation script:

```bash
python validate.py
```

Execute SQL analysis:

```bash
python run_sql.py
```

The executed exploratory analysis is available in `EDA.ipynb`. Install Jupyter separately if you wish to rerun the notebook.

## Limitations

- The findings are descriptive and do not establish causation.
- Actual revenue and customer lifetime value are unavailable.
- Small customer segments require careful interpretation.
- Segmentation thresholds are analytical choices rather than official banking standards.
- The findings should not be generalized to the entire European banking industry without further validation.

## Author

**Kirtana Kalambe**

- Bachelor of Engineering — Computer Engineering
- Terna Engineering College
- Data Analytics Internship — Unified Mentor
- [GitHub](https://github.com/Kirtana27)
- [LinkedIn](https://www.linkedin.com/in/kirtana-kalambe-6298b3288/)

---

Developed as part of the Unified Mentor Data Analytics Internship, 2026.
