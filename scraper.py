import os
import json
import  requests
import pandas as pd
from bs4 import BeautifulSoup



categories = {}

with open('categories.json', 'r') as f:
    categories = json.load(f)

def scrape_website(category=''):
    results = []
    valid = True
    i = 1
    substitute = ('/' + categories[category] + '/') if categories[category] else "_1/"
    url = f'https://books.toscrape.com/catalogue/category/books{substitute}index.html'
    while valid:
        response = requests.get(url)
        if response.status_code == 200:
            page_dom = BeautifulSoup(response.content, 'html.parser')
            books = page_dom.select('article.product_pod')
            for book in books:
                results.append({
                    'title': book.select_one('h3 a').get('title').strip(),
                    'price': book.select_one('p.price_color').get_text(strip=True),
                    'availability': book.select_one('p.availability').get_text(strip=True),
                })

            i += 1
            url = f'https://books.toscrape.com/catalogue/category/books{substitute}page-{i}.html'
        else:
            valid = False

    return results

def to_csv(data):
    results = "Title,Price,Availability\n"
    for book in data:
        results += f'"{book["title"]}", {book["price"]}, {book["availability"]}\n'
    return results

def write_to_csv(data):
    with open('results.csv', 'w', encoding='utf-8') as f:
        f.write(data)

def filter_by_title(keyword):
    books = pd.read_csv("results.csv")
    filtered_books = books[books['Title'].str.contains(keyword, case=False, na=False)]
    return filtered_books.to_csv(index=False)

def filter_by_price(min_price, max_price):
    books = pd.read_csv('results.csv')
    filtered_books = books[books['Price'].str.replace('£', '').astype(float).between(float(min_price), float(max_price))]
    return filtered_books.to_csv(index=False)

def filter_by_stock(availability):
    books = pd.read_csv('results.csv')
    if availability == 'In Stock':
        filtered_books = books[books['Availability'].str.contains('In stock', case=False, na=False)]
    else:
        filtered_books = books[~books['Availability'].str.contains('In stock', case=False, na=False)]
    return filtered_books.to_csv(index=False)