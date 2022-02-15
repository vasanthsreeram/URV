import requests
from bs4 import BeautifulSoup
import cloudscraper


scraper = cloudscraper.create_scraper(
    browser={
        'custom': 'ScraperBot/1.0',
    },
    delay=10
)
soup = BeautifulSoup(scraper.get('https://www.99.co/singapore/sale?sort_field=recency&sort_order=desc').text, 'html.parser')
listings_box = soup.find_all(attrs={"class": ""})[62]
listing_boxes = listings_box.find_all(attrs={"data-testid": "searchListingItem"})
lisiting = []
