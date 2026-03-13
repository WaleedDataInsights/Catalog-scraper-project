
from scraper.crawler import crawl_catalog
from scraper.exporters import export_products, export_summary

def main():
    print("Scraper started")
    products = crawl_catalog()
    df = export_products(products)
    export_summary(df)
    print("Scraping completed")

if __name__ == "__main__":
    main()
