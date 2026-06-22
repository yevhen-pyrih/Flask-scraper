document.getElementById('scraper-form').addEventListener('submit', function() {
    document.querySelector('.loader').classList.toggle('active');
    document.querySelector('.results-section').innerHTML = ''; // Clear previous results
    document.querySelector('#scrape-btn').disabled = true; // Disable the button
});