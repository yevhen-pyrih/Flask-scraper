from flask import Flask, render_template, request, redirect, url_for
import scraper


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

    filtered_results = None
    if input_data['check-title']:
        filtered_results = scraper.filter_by_title(input_data['title-keyword'])
        scraper.write_to_csv(filtered_results)
    if input_data['check-price']:
        filtered_results = scraper.filter_by_price(input_data['min-price'], input_data['max-price'])
        scraper.write_to_csv(filtered_results)
    if input_data['check-stock']:
        filtered_results = scraper.filter_by_stock(input_data['availability'])
        scraper.write_to_csv(filtered_results)

    with open('results.csv', 'r', encoding='utf-8') as f:
        csv_content = f.read()

    with open('templates/results.html', 'w', encoding='utf-8') as f:
        f.write('{% extends "index.html" %} \n')
        f.write("{% block content %} \n")
        f.write(csv_content)
        f.write("{% endblock %}")
    return redirect(url_for('results'))


if __name__ == '__main__':
    app.run(debug=True)