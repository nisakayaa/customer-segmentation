"""Generate synthetic transaction data with realistic customer behavior."""
import pandas as pd
import numpy as np
from pathlib import Path

np.random.seed(42)

N_CUSTOMERS = 1000
START_DATE = pd.Timestamp("2024-01-01")
END_DATE = pd.Timestamp("2024-12-31")
DAYS = (END_DATE - START_DATE).days

# Customer behavior archetypes
def gen_customer(cid):
    archetype = np.random.choice(
        ["champion", "loyal", "potential", "atrisk", "hibernating"],
        p=[0.10, 0.20, 0.25, 0.20, 0.25],
    )
    if archetype == "champion":
        n_orders = np.random.randint(15, 40)
        recency_cutoff = DAYS - np.random.randint(0, 15)
        avg_price = np.random.uniform(80, 200)
    elif archetype == "loyal":
        n_orders = np.random.randint(8, 20)
        recency_cutoff = DAYS - np.random.randint(0, 45)
        avg_price = np.random.uniform(40, 100)
    elif archetype == "potential":
        n_orders = np.random.randint(2, 6)
        recency_cutoff = DAYS - np.random.randint(0, 30)
        avg_price = np.random.uniform(30, 80)
    elif archetype == "atrisk":
        n_orders = np.random.randint(8, 20)
        recency_cutoff = np.random.randint(0, 60)  # old
        avg_price = np.random.uniform(50, 150)
    else:  # hibernating
        n_orders = np.random.randint(1, 4)
        recency_cutoff = np.random.randint(0, 60)
        avg_price = np.random.uniform(20, 60)

    rows = []
    for o in range(n_orders):
        day = np.random.randint(max(0, recency_cutoff - 200), recency_cutoff + 1)
        date = START_DATE + pd.Timedelta(days=day)
        items = np.random.randint(1, 5)
        price = round(avg_price * np.random.uniform(0.7, 1.5), 2)
        rows.append({
            "CustomerID": cid,
            "InvoiceNo": f"INV{cid:04d}-{o:03d}",
            "InvoiceDate": date.strftime("%Y-%m-%d"),
            "Quantity": items,
            "UnitPrice": price,
            "TotalPrice": round(items * price, 2),
        })
    return rows


all_rows = []
for cid in range(1, N_CUSTOMERS + 1):
    all_rows.extend(gen_customer(cid))

if __name__ == "__main__":
    df = pd.DataFrame(all_rows)
    out = Path(__file__).resolve().parents[1] / "data" / "transactions.csv"
    out.parent.mkdir(exist_ok=True)
    df.to_csv(out, index=False)
    print(f"✅ Generated {len(df):,} transactions for {N_CUSTOMERS} customers → {out}")
