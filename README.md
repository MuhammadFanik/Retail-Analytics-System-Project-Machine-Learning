# Retail Intelligence & Recommendation System
SQL-first portfolio project using MySQL, SQLAlchemy, pandas and scikit-learn. Turn historical retail transactions into retention, customer segments, association rules and ranked recommendations.

## Architecture
Olist CSV → validated MySQL core tables → parameterized SQL → pandas → segmentation / basket mining / ranking → JSON → static interactive dashboard.

## Start
See START_HERE.md. GitHub: [add URL]. Live demo: [add URL]. No real dataset or trained artifacts are included: the download was blocked in the build environment. Four automated fixture tests passed; MySQL and browser end-to-end validation remain outstanding.

## Dataset
https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce — Olist, approximately 100,000 orders from 2016–2018. Reported license CC BY-NC-SA 4.0; verify the data card before redistribution. Do not publish raw data, customer identifiers or derived files without checking terms. Only four core relations are loaded. Revenue means merchandise price, not profit or payment total. Funnel is order lifecycle, not web conversion. Cohort months without purchases are omitted; incomplete follow-up periods are censored, not zero retention.

## Methods
RFM uses customer_unique_id, delivered orders and order-level item aggregation. K-means, Ward hierarchical, GMM and DBSCAN are compared on a common 3,000-customer sample. PCA and t-SNE produce viewing coordinates. Pairwise basket rules use distinct products per order. Popularity, cosine item-kNN and implicit truncated SVD are compared on a global temporal split, with previously purchased products excluded. Ranking is conditional on warm users with unseen known products; coverage is reported separately.

## Results
Run locally to populate artifacts/results.json and docs/index.html. No Olist scores are claimed. Dashboard displays exported snapshots, not live SQL or arbitrary model inference. See VERIFICATION.md.
