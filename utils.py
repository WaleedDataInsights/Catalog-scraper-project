
import requests
from urllib.parse import urljoin

def fetch_page(url):
    try:
        r = requests.get(url, timeout=10)
        r.raise_for_status()
        return r.text
    except:
        return None

def resolve_url(base, link):
    return urljoin(base, link)

def clean_text(text):
    if text:
        return text.strip()
    return ""

def clean_price(price):
    try:
        return float(price.replace("$","").strip())
    except:
        return None
