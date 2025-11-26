import re
import socket
import ssl
import requests
import tldextract
import numpy as np
import dns.resolver
from urllib.parse import urlparse
from datetime import datetime, timedelta
import whois

def count_chars(text, chars):
    return sum(text.count(c) for c in chars)

def extract_features(url):
    parsed = urlparse(url)
    extracted = tldextract.extract(url)
    domain = extracted.registered_domain
    subdomain = extracted.subdomain
    path = parsed.path
    file = path.split('/')[-1] if '/' in path else path
    params = parsed.query

    features = {}

    # URL-based features
    features['length_url'] = len(url)
    features['qty_slash_url'] = url.count('/')
    features['qty_dot_url'] = url.count('.')
    features['qty_hyphen_url'] = url.count('-')
    features['qty_underline_url'] = url.count('_')
    features['qty_questionmark_url'] = url.count('?')
    features['qty_equal_url'] = url.count('=')
    features['qty_at_url'] = url.count('@')
    features['qty_and_url'] = url.count('&')
    features['qty_percent_url'] = url.count('%')
    features['qty_hashtag_url'] = url.count('#')
    features['qty_plus_url'] = url.count('+')
    features['qty_comma_url'] = url.count(',')
    features['directory_length'] = len(path)

    # Domain-based
    features['domain_length'] = len(domain)
    features['domain_in_ip'] = 1 if bool(re.match(r'\d+\.\d+\.\d+\.\d+', domain)) else 0
    features['qty_vowels_domain'] = count_chars(domain, "aeiou")
    features['qty_dot_domain'] = domain.count('.')
    features['qty_hyphen_domain'] = domain.count('-')
    features['qty_underline_domain'] = domain.count('_')
    features['qty_digit_domain'] = sum(c.isdigit() for c in domain)

    # WHOIS info
    try:
        w = whois.whois(domain)
        activation = w.creation_date
        expiration = w.expiration_date
        if isinstance(activation, list): activation = activation[0]
        if isinstance(expiration, list): expiration = expiration[0]
        if not isinstance(activation, datetime): activation = datetime.now()
        if not isinstance(expiration, datetime): expiration = datetime.now() + timedelta(days=365)

        features['time_domain_activation'] = (datetime.now() - activation).days
        features['time_domain_expiration'] = (expiration - datetime.now()).days
    except:
        features['time_domain_activation'] = 2000
        features['time_domain_expiration'] = 365

    # DNS Stats (safe)
    def safe_dns(record, default):
        try:
            return len(dns.resolver.resolve(domain, record))
        except:
            return default

    features['qty_ip_resolved'] = safe_dns('A', 2)
    features['qty_nameservers'] = safe_dns('NS', 2)
    features['qty_mx_servers'] = safe_dns('MX', 1)

    try:
        features['ttl_hostname'] = dns.resolver.resolve(domain)[0].ttl
    except:
        features['ttl_hostname'] = 300

    # SSL Certificate
    try:
        ssl_ctx = ssl.create_default_context()
        with socket.create_connection((domain, 443), timeout=3) as sock:
            with ssl_ctx.wrap_socket(sock, server_hostname=domain):
                pass
        features['tls_ssl_certificate'] = 1
    except:
        features['tls_ssl_certificate'] = 0

    # Google / Shortening / Email
    features['url_google_index'] = 1 if "google.com/search" in url else 0
    features['domain_google_index'] = 1 if "site:" in url else 0
    features['url_shortened'] = 1 if parsed.netloc in ["bit.ly","tinyurl.com"] else 0
    features['email_in_url'] = 1 if '@' in url else 0

    # Redirect count
    try:
        response = requests.get(url, timeout=3)
        features['qty_redirects'] = len(response.history)
    except:
        features['qty_redirects'] = 0

    # File-based features (NEW)
    features['file_length'] = len(file)
    features['qty_dot_file'] = file.count('.')
    # features['qty_questionmark_file'] = file.count('?')
    features['qty_underline_file'] = file.count('_')
    # features['qty_slash_file'] = file.count('/')

    # Directory-based features (NEW)
    features['qty_dot_directory'] = path.count('.')

    # Params-based (NEW)
    features['params_length'] = len(params)
    features['qty_hyphen_params'] = params.count('-')

    # Other structural
    features['server_client_domain'] = 1 if subdomain else 0
    features['tld_present_params'] = 1 if extracted.suffix else 0

    return np.array(list(features.values())).reshape(1, -1)
