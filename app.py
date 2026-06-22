import os
import pandas as pd
import scraper
from flask import Flask, render_template, request, redirect, url_for


app = Flask(__name__)

@app.route('/', methods=['GET'])
def index():
    return render_template('index.html')

@app.route('/results', methods=['GET'])
def results():
    return render_template('results.html')  

@app.route('/submit', methods=['POST'])
def submit():
    input_data = {
            "category": request.form.get('category'),
            "check-title": request.form.get('limit_title'),
            "title-keyword": request.form.get('title_keyword'),
            "check-price": request.form.get('limit_price'),
            "min-price": request.form.get('min-price'),
            "max-price": request.form.get('max-price'),
            "check-stock": request.form.get('limit_stock'),
            "availability": request.form.get('availability')
            }
    results = scraper.scrape_website(input_data['category'])

    scraper.write_to_csv(scraper.to_csv(results))
    filtered_results = pd.read_csv('results.csv')
    os.remove('results.csv')
    if input_data['check-title']:
        filtered_results = scraper.filter_by_title(filtered_results, input_data['title-keyword'])
    if input_data['check-price']:
        filtered_results = scraper.filter_by_price(filtered_results, input_data['min-price'], input_data['max-price'])
    if input_data['check-stock']:
        filtered_results = scraper.filter_by_stock(filtered_results, input_data['availability'])

    with open('templates/results.html', 'w', encoding='utf-8') as f:
        f.write('{% extends "index.html" %} \n')
        f.write("{% block content %} \n")
        html_element = line_template("Title", "Price", "Availability")
        for row in filtered_results.itertuples():
            html_element += line_template(row.Title, row.Price, row.Availability)
        f.write(html_element)
        f.write("{% endblock %}")
    return redirect(url_for('results'))


def line_template(a, b, c):
    return f"| <span class='yellow'>{a}</span> - <span class='blue'>{b}</span> - <span class='green'>{c}</span> |<br>"
if __name__ == '__main__':
    app.run(debug=True)