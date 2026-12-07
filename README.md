# Data Analytics Portfolio Projects

Three end-to-end portfolio projects using Python, SQL, Power BI, and DAX. Each project includes data, executable analysis, SQL queries, dashboard measures, and a project-specific README.

## Projects
1. [Supply Chain & Delivery Risk Intelligence](01-supply-chain-delivery-risk/README.md) — late delivery, shipping performance, revenue exposure.
2. [E-commerce Product Funnel Analytics](02-ecommerce-product-funnel/README.md) — session-based conversion funnel, source/product/device analysis.
3. [Credit Risk & Loan Portfolio Analysis](03-credit-risk-loan-portfolio/README.md) — simulated default risk, portfolio exposure, risk segmentation.

## Quick start
Open any project folder and run:
```bash
pip install -r requirements.txt
python analysis.py
```
Each analysis writes reproducible tables and charts into its `outputs/` directory. Outputs are generated and not committed by default; data is included.

## Data transparency
All included records are synthetic and generated with fixed random seeds for reproducibility. Clearly disclose this when presenting the projects. The repository is designed to demonstrate analytical workflow and tooling, not to make claims about real companies.

## Publish to GitHub
1. Extract the ZIP and create a new public repository on GitHub.
2. Upload the extracted project folders and root README (or use GitHub Desktop: Add Existing Repository).
3. Keep the generated CSV files and synthetic-data disclosure; do not replace them with private customer data.
4. In each project, import the CSV using `sql/schema.sql` before running `analysis_queries.sql`.
5. In Power BI Desktop, use **Get Data → Text/CSV** to import the project's CSV. Apply the DAX measures and report layout from the `powerbi/` guide, then save your own `.pbix` file.

Note: A Power BI `.pbix` file is not included because it must be authored and saved in Power BI Desktop; the datasets, analysis scripts, SQL, and dashboard specifications are provided and runnable.
