import joblib
import numpy as np
import sys
sys.path.append('.')
from features.url_features import features_to_vector

m = joblib.load('models/xgb_model.pkl')

urls = [
    'https://www.google.com',
    'https://www.github.com',
    'http://login-secure.verify-account.tk/paypal/update?user=1',
    'http://192.168.1.1/banking/confirm-password',
]

for url in urls:
    f = np.array(features_to_vector(url)).reshape(1, -1)
    prob = m.predict_proba(f)[0][1]
    print(f'{prob:.4f} - {url}')