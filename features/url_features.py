import re
import math
import tldextract
from urllib.parse import urlparse

def get_entropy(text):
    if not text:
        return 0
    prob = [text.count(c) / len(text) for c in set(text)]
    return -sum(p * math.log2(p) for p in prob)

def extract_features(url):
    features = {}

    features['url_length'] = len(url)
    features['num_dots'] = url.count('.')
    features['num_hyphens'] = url.count('-')
    features['num_underscores'] = url.count('_')
    features['num_slashes'] = url.count('/')
    features['num_question_marks'] = url.count('?')
    features['num_equals'] = url.count('=')
    features['num_at'] = url.count('@')
    features['num_ampersands'] = url.count('&')
    features['num_digits'] = sum(c.isdigit() for c in url)

    parsed = urlparse(url)
    ext = tldextract.extract(url)

    domain = ext.domain
    subdomain = ext.subdomain
    tld = ext.suffix

    features['domain_length'] = len(domain)
    features['subdomain_length'] = len(subdomain) if subdomain else 0
    features['num_subdomains'] = subdomain.count('.') + 1 if subdomain else 0
    features['domain_entropy'] = get_entropy(domain)

    features['has_ip'] = 1 if re.match(
        r'\d{1,3}(\.\d{1,3}){3}', parsed.netloc) else 0

    suspicious_tlds = {'tk', 'ml', 'ga', 'cf', 'gq', 'xyz', 'top',
                       'pw', 'click', 'link'}
    features['suspicious_tld'] = 1 if tld in suspicious_tlds else 0

    path = parsed.path
    features['path_length'] = len(path)
    features['path_depth'] = path.count('/')

    phishing_keywords = ['login', 'verify', 'secure', 'account', 'update',
                         'banking', 'confirm', 'password', 'signin',
                         'webscr', 'suspended', 'limited']
    features['has_phishing_keyword'] = 1 if any(
        kw in url.lower() for kw in phishing_keywords) else 0

    # 0 = no https (suspicious), 1 = has https (safer)
    features['no_https'] = 0 if parsed.scheme == 'https' else 1
    features['has_double_slash'] = 1 if '//' in path else 0
    features['has_encoded_chars'] = 1 if '%' in url else 0
    features['domain_in_path'] = 1 if domain and domain in path else 0
    features['long_url'] = 1 if len(url) > 75 else 0

    return features

def features_to_vector(url):
    f = extract_features(url)
    return list(f.values())

def feature_names():
    dummy = extract_features("http://example.com")
    return list(dummy.keys())