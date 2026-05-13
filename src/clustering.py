"""
K-Means Clustering for RFM Data
================================
Validates RFM segmentation with unsupervised K-Means clustering.
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
from pathlib import Path


def prepare_features(rfm: pd.DataFrame) -> np.ndarray:
    """Log-transform skewed features and scale."""
    features = rfm[["Recency", "Frequency", "Monetary"]].copy()
    features["Recency"] = np.log1p(features["Recency"])
    features["Frequency"] = np.log1p(features["Frequency"])
    features["Monetary"] = np.log1p(features["Monetary"])

    scaler = StandardScaler()
    return scaler.fit_transform(features)


def find_optimal_k(X: np.ndarray, k_range=range(2, 11)) -> dict:
    """Use elbow method to suggest optimal cluster count."""
    inertias = []
    for k in k_range:
        km = KMeans(n_clusters=k, random_state=42, n_init=10)
        km.fit(X)
        inertias.append(km.inertia_)
    return dict(zip(k_range, inertias))


def fit_kmeans(X: np.ndarray, k: int = 5) -> np.ndarray:
    """Fit K-Means and return cluster labels."""
    km = KMeans(n_clusters=k, random_state=42, n_init=10)
    return km.fit_predict(X)


def plot_elbow(inertias: dict, save_path: str = None):
    """Plot elbow chart."""
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.plot(list(inertias.keys()), list(inertias.values()), "o-", color="navy")
    ax.set_xlabel("Number of Clusters (k)")
    ax.set_ylabel("Inertia")
    ax.set_title("Elbow Method for Optimal k")
    plt.tight_layout()
    if save_path:
        plt.savefig(save_path, dpi=150)
    plt.show()


if __name__ == "__main__":
    project_root = Path(__file__).resolve().parents[1]
    rfm = pd.read_csv(project_root / "outputs" / "rfm_segments.csv", index_col=0)

    X = prepare_features(rfm)
    inertias = find_optimal_k(X)
    print("Inertias by k:")
    for k, i in inertias.items():
        print(f"  k={k}: {i:,.1f}")

    images = project_root / "images"
    images.mkdir(exist_ok=True)
    plot_elbow(inertias, save_path=str(images / "elbow.png"))

    labels = fit_kmeans(X, k=5)
    rfm["Cluster"] = labels
    rfm.to_csv(project_root / "outputs" / "rfm_clustered.csv")
    print(f"\n✅ Clustering complete. Sample:")
    print(rfm.groupby("Cluster")[["Recency", "Frequency", "Monetary"]].mean())
