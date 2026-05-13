"""
RFM Analysis Module
====================
Recency, Frequency, Monetary segmentation for customer analytics.
"""

import pandas as pd
import numpy as np
from pathlib import Path
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_style("whitegrid")


def calculate_rfm(df: pd.DataFrame, snapshot_date=None) -> pd.DataFrame:
    """
    Calculate RFM metrics per customer.

    Args:
        df: DataFrame with columns [CustomerID, InvoiceDate, InvoiceNo, TotalPrice]
        snapshot_date: Reference date for recency calculation (defaults to max+1)

    Returns:
        DataFrame indexed by CustomerID with R, F, M columns.
    """
    df = df.copy()
    df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

    if snapshot_date is None:
        snapshot_date = df["InvoiceDate"].max() + pd.Timedelta(days=1)

    rfm = df.groupby("CustomerID").agg(
        Recency=("InvoiceDate", lambda x: (snapshot_date - x.max()).days),
        Frequency=("InvoiceNo", "nunique"),
        Monetary=("TotalPrice", "sum"),
    )
    return rfm


def score_rfm(rfm: pd.DataFrame) -> pd.DataFrame:
    """Assign quintile scores 1-5 for each RFM dimension."""
    rfm = rfm.copy()
    # Recency: lower is better → reverse
    rfm["R_Score"] = pd.qcut(rfm["Recency"], 5, labels=[5, 4, 3, 2, 1]).astype(int)
    rfm["F_Score"] = pd.qcut(
        rfm["Frequency"].rank(method="first"), 5, labels=[1, 2, 3, 4, 5]
    ).astype(int)
    rfm["M_Score"] = pd.qcut(rfm["Monetary"], 5, labels=[1, 2, 3, 4, 5]).astype(int)
    rfm["RFM_Score"] = (
        rfm["R_Score"].astype(str)
        + rfm["F_Score"].astype(str)
        + rfm["M_Score"].astype(str)
    )
    return rfm


def assign_segment(row) -> str:
    """Map RFM scores to descriptive segments."""
    r, f, m = row["R_Score"], row["F_Score"], row["M_Score"]
    if r >= 4 and f >= 4 and m >= 4:
        return "🌟 Champions"
    if r >= 3 and f >= 3 and m >= 3:
        return "💎 Loyal Customers"
    if r >= 3 and f <= 3:
        return "🌱 Potential Loyalists"
    if r <= 2 and f >= 3:
        return "⚠️ At Risk"
    if r <= 2 and f <= 2:
        return "💤 Hibernating"
    return "🔄 Others"


def segment_customers(rfm: pd.DataFrame) -> pd.DataFrame:
    """Add segment labels to RFM dataframe."""
    rfm = rfm.copy()
    rfm["Segment"] = rfm.apply(assign_segment, axis=1)
    return rfm


def plot_segment_distribution(rfm: pd.DataFrame, save_path: str = None):
    """Bar chart of customer counts per segment."""
    counts = rfm["Segment"].value_counts()
    fig, ax = plt.subplots(figsize=(10, 6))
    counts.plot(kind="barh", color="teal", ax=ax)
    ax.set_title("Customer Segments Distribution", fontsize=14, fontweight="bold")
    ax.set_xlabel("Number of Customers")
    plt.tight_layout()
    if save_path:
        plt.savefig(save_path, dpi=150, bbox_inches="tight")
    plt.show()


def main():
    project_root = Path(__file__).resolve().parents[1]
    df = pd.read_csv(project_root / "data" / "transactions.csv")

    print("📊 Calculating RFM metrics...")
    rfm = calculate_rfm(df)
    print(rfm.head())

    print("\n🎯 Scoring RFM...")
    rfm = score_rfm(rfm)
    print(rfm.head())

    print("\n🏷️  Assigning segments...")
    rfm = segment_customers(rfm)
    print(rfm["Segment"].value_counts())

    # Save outputs
    out = project_root / "outputs" / "rfm_segments.csv"
    out.parent.mkdir(exist_ok=True)
    rfm.to_csv(out)
    print(f"\n✅ Saved → {out}")

    images = project_root / "images"
    images.mkdir(exist_ok=True)
    plot_segment_distribution(rfm, save_path=str(images / "segments.png"))


if __name__ == "__main__":
    main()
