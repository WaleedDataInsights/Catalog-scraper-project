
from .utils import fetch_page, resolve_url
from .parsers import parse_categories, parse_product_links, parse_product_detail

BASE = "https://webscraper.io/test-sites/e-commerce/static"

def crawl_catalog():
    html = fetch_page(BASE)
    categories = parse_categories(html)
    products = []

    for cat in categories:
        page = 1
        while True:
            page_url = resolve_url(BASE, cat) + f"?page={page}"
            page_html = fetch_page(page_url)

            if not page_html:
                break

            product_links = parse_product_links(page_html)
            if not product_links:
                break

            for link in product_links:
                product_url = resolve_url(BASE, link)
                detail_html = fetch_page(product_url)

                if not detail_html:
                    continue

                product = parse_product_detail(detail_html)
                product["url"] = product_url
                product["page"] = page

                products.append(product)

            page += 1

    return products
