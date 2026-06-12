import pandas as pd
import numpy as np
import sys
sys.path.append('.')
from features.url_features import extract_features
df = pd.read_csv('data/malicious_phish.csv')
df = df[df['type'].isin(['benign', 'phishing'])]

print("=== SAMPLE PHISHING URLs + features ===")
for url in df[df['type']=='phishing']['url'].head(5).tolist():
    f = extract_features(url)
    print(f"\nURL: {url}")
    print(f"  no_https={f['no_https']} | domain_in_path={f['domain_in_path']} | long_url={f['long_url']} | suspicious_tld={f['suspicious_tld']}")

print("\n=== SAMPLE BENIGN URLs + features ===")
for url in df[df['type']=='benign']['url'].head(5).tolist():
    f = extract_features(url)
    print(f"\nURL: {url}")
    print(f"  no_https={f['no_https']} | domain_in_path={f['domain_in_path']} | long_url={f['long_url']} | suspicious_tld={f['suspicious_tld']}")