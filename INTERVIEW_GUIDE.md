# Interview guide
30 seconds: This SQL-first retail project converts relational purchase data into lifecycle analytics, RFM segments, product affinities and ranked recommendations. I designed it to avoid join fanout and temporal leakage and compare models using appropriate unsupervised and ranking metrics. Implementation was AI-assisted; real-data validation is pending.
Two minutes: Explain source tables and grain, customer_unique_id versus customer_id, preaggregation, date cutoff, clustering sample, sparse implicit matrix, chronological holdout, warm-user coverage and static deployment tradeoffs.

Q: Why SQL first? A: Push joins and aggregation into the database; preserve consistent feature definitions and reduce transfer volume.
Q: Why not join payments and items? A: Many-to-many fanout inflates totals.
Q: Why RFM? A: Compact transactional behavior features; recency is not a churn label.
Q: Why scale? A: Distance algorithms otherwise favor large-scale monetary values.
Q: DBSCAN versus K-means? A: Density/noise versus centroid partition; compare coverage.
Q: Why t-SNE only for viewing? A: Local-neighborhood visualization distorts global distances and has no stable native transform.
Q: Why lift? A: Adjusts confidence for base rate.
Q: Why ranking metrics? A: Users see a short ordered list, not a binary classification per item.
Q: What is leakage? A: Future interactions or fulfillment information entering training before available.
Q: Cold start? A: Report excluded users/products; production fallback to popularity or content.
Q: Why no API? A: Static snapshot avoids exposing database and hosting costs; live scoring would require backend, artifact persistence and monitoring.
Q: What would you improve? A: Validation split, bootstrap stability, content features, approximate neighbor search, full-scale scoring, and online A/B tests.
