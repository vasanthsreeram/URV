# This code keeps on getting new listings from PropertyGuru.com and displays the URL of new lisitings and the respective ids in a dictionary.
# Test Commit
import cloudscraper
import time
from bs4 import BeautifulSoup
from extractor import *
 

scraper = cloudscraper.create_scraper(
    browser={
        'custom': 'ScraperBot/1.0',
    },
    delay=10
)

known_ids = GetKnown(url)

while True:
    soup = BeautifulSoup(scraper.get(url).text, 'html.parser')
    listings = GetListings(soup)
    new_ids, known_ids = NewListings(listings, known_ids)
    print(new_ids)  # Here is where the newly listed property is displayed! 
