# LinkedIn draft — publish after local validation
What if an e-commerce database could tell us more than just how much was sold?

I've been building a SQL-first Retail Intelligence & Recommendation System, using the Olist Brazilian e-commerce dataset to connect transactional analytics with customer segmentation and product discovery.

The project brings together advanced MySQL queries (CTEs, window functions, retention cohorts and order lifecycle funnels), RFM segmentation with four clustering approaches, market basket analysis using support, confidence and lift, and recommendation systems using item-based kNN and SVD.

A key focus was avoiding inflated revenue from relational joins and future-data leakage in recommendation evaluation. Instead of accuracy, the ranking pipeline uses Precision@K, Recall@K and NDCG, alongside warm-user coverage.

Results: [insert verified metrics and findings after running]. The browser dashboard presents the exported analytics and example recommendations. This was an AI-assisted implementation that I am studying and validating locally.

Tech stack: MySQL, SQLAlchemy, Python, pandas, scikit-learn, HTML and JavaScript.
GitHub: [link]
Live dashboard: [link]

I'd love to hear how others approach sparse retail recommendation data.
#DataScience #SQL #MachineLearning #RecommendationSystems #RetailAnalytics

Suggested attachments: actual dashboard screenshot, retention table, cluster profiles and ranking comparison after execution.
