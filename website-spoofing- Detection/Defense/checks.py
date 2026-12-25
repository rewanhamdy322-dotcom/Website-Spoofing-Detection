import urllib.parse
import re
def check_ip(url):
    pattern = r'(\d{1,3}\.){3}\d{1,3}'
    if re.search(pattern, url):
        return True
    return False
def check_length(url):
    if len(url) > 75:
        return True
    return False
def check_symbols(url):
    if url.count('@') > 0 or url.count('-') > 2:
        return True
    return False
def check_brand_spoof(url):
    parsed = urllib.parse.urlparse(url)
    domain = parsed.netloc
    suspicious_brands = ['microsoft', 'login', 'update', 'secure', 'account']
    for brand in suspicious_brands:
        if brand in domain and 'microsoft.com' not in domain:
            return True
    return False
def check_https(url):
    if url.startswith('http://'):
        return True
    return False
