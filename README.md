# European Banking Churn Intelligence
Unified Mentor internship project. Descriptive customer segmentation and churn analysis using Python, pandas, Plotly and Streamlit.

## Run locally
`python -m pip install -r requirements.txt`

`python -m streamlit run app.py`

## Data
Provided by Unified Mentor. Names and customer IDs removed. Verify redistribution permission before publishing any data; anonymization alone does not establish permission. The dataset contains 10,000 records and 2,037 exits (20.37%).

## Methodology
See the dashboard Methodology tab for segmentation thresholds and KPI formulas. Account balance is not revenue loss. Descriptive associations do not establish causation.

## Analysis and verification
Run `python validate.py` and `python run_sql.py` from the project root. `EDA.ipynb` contains executed exploratory analysis; install Jupyter separately only if you want to rerun it. The dashboard uses aggregate charts, a fixed full-dataset high-balance threshold and a geographic risk index relative to full-dataset churn. Dataset redistribution permission must be confirmed before publishing the CSV; removal of direct identifiers alone does not guarantee anonymity. Do not publish without authorization.
