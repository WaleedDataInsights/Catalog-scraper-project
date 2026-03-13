
from bs4 import BeautifulSoup
from .utils import clean_text, clean_price

def parse_categories(html):
    soup = BeautifulSoup(html,"html.parser")
    categories = []
    for a in soup.select(".sidebar-nav a"):
        link = a.get("href")
        if link:
            categories.append(link)
    return categories

def parse_product_links(html):
    soup = BeautifulSoup(html,"html.parser")
    links = []
    for item in soup.select(".thumbnail"):
        a = item.select_one("a.title")
        if a:
            links.append(a.get("href"))
    return links

def parse_product_detail(html):
    soup = BeautifulSoup(html,"html.parser")

    title = clean_text(soup.select_one(".title").text)
    price = clean_price(soup.select_one(".price").text)
    description = clean_text(soup.select_one(".description").text)
    reviews = clean_text(soup.select_one(".ratings p.pull-right").text)
    image = soup.select_one(".img-responsive")["src"]

    return {
        "title":title,
        "price":price,
        "description":description,
        "reviews":reviews,
        "image":image
    }
