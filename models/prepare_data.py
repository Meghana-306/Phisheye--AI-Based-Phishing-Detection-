import pandas as pd
import numpy as np
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from features.url_features import features_to_vector, feature_names
from tqdm import tqdm

def load_and_prepare(csv_path, url_col='url', label_col='type'):

    print("Loading dataset...")
    df = pd.read_csv(csv_path)

    print(f"Total rows: {len(df)}")
    print(f"Labels: {df[label_col].value_counts().to_dict()}")

    df = df[df[label_col].isin(['benign', 'phishing'])]
    df = df.sample(frac=1, random_state=42).reset_index(drop=True)

    print(f"\nExtracting features from {len(df)} URLs...")
    X = []
    failed = 0
    for url in tqdm(df[url_col].tolist()):
        try:
            X.append(features_to_vector(str(url)))
        except Exception:
            X.append([0] * len(feature_names()))
            failed += 1

    if failed:
        print(f"Warning: {failed} URLs failed")

    y = (df[label_col] == 'phishing').astype(int).tolist()

    return np.array(X), np.array(y), feature_names()

if __name__ == "__main__":
    X, y, names = load_and_prepare("data/clean_dataset.csv")
    print(f"\nFeature matrix shape: {X.shape}")
    print(f"Phishing samples: {y.sum()}")
    print(f"Legit samples: {(y==0).sum()}")

    np.save("data/X.npy", X)
    np.save("data/y.npy", y)
    print("\nSaved X.npy and y.npy")
    print("Data preparation complete!")