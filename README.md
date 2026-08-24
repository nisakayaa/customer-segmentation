# Customer Segmentation with RFM and K-Means

Segments 1,000 customers by recency, frequency and monetary value, then checks whether K-Means finds the same groups on its own. The 9,752 transactions are synthetic, generated from five behaviour archetypes, so the segments recover a structure I planted rather than discovering a new one.

I picked RFM because it needs three columns and no model, which made it a good place to start before the clustering half.

## What came out

Rule-based scoring puts customers into five segments: 232 hibernating, 210 loyal, 205 potential loyalist, 188 champion, 165 at risk. Revenue is concentrated but not dramatically so, the top 15% of customers account for 54% of it and the top 20% for 62%.

K-Means on log-transformed, scaled RFM produces cleanly separated groups at k=5. The extremes are unambiguous: one cluster averages 27.9 orders and $10,721 spent with 14 days since the last purchase, another averages 2 orders and $223 with 331 days. The elbow curve drops steeply to k=4 (1402, 862, 467) and flattens after, so k=4 is the better-supported choice and the hardcoded k=5 in `clustering.py` is a decision I made to match the RFM segment count rather than one the data argued for.

## Running it

```bash
pip install -r requirements.txt
python src/generate_data.py
python src/rfm.py          # writes outputs/rfm_segments.csv
python src/clustering.py   # reads that file, so run it second
```

On Windows, set `PYTHONIOENCODING=utf-8` first or the emoji in the print statements will raise `UnicodeEncodeError`.

`assign_segment` defines an "Others" bucket that no customer ever falls into, and I never validated k with a silhouette score. Both are worth fixing.

Built with pandas, numpy, scikit-learn, matplotlib and seaborn.
