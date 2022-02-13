import cloudscraper
import time
from bs4 import BeautifulSoup
global scraper

scraper = cloudscraper.create_scraper(
    browser={
        'custom': 'ScraperBot/1.0',
    },
    delay=10
)
url = "https://www.propertyguru.com.sg/property-for-sale?sort=date&order=desc"


def GetListings(soup):
    return soup.find(id="listings-container").find_all("div", {"class": "listing-card"},{"class": "listing-card-sale"})


def GetKnown(url):
    global scraper
    known_ids = {}
    soup = BeautifulSoup(scraper.get(url).text, 'html.parser')
    listings = GetListings(soup)
    for items in listings:
        items = BeautifulSoup(str(items),'html.parser')
        listing_id = [item['data-listing-id'] for item in items.find_all('div', attrs={'data-listing-id' : True})][0]
        link = [item["href"] for item in items.find_all("a",attrs={"class":"nav-link"})][0]
        known_ids[listing_id] = link
    return known_ids


def NewListings(listings, known_ids):
    new_known_ids = {}
    for items in listings:
        items = BeautifulSoup(str(items),'html.parser')
        listing_id = [item['data-listing-id'] for item in items.find_all('div', attrs={'data-listing-id' : True})][0]
        link = [item["href"] for item in items.find_all("a",attrs={"class":"nav-link"})][0]
        new_known_ids[listing_id] = link
    new_ids = {}
    for id in new_known_ids:
        if id not in known_ids:
            new_ids[id] = new_known_ids[id]
    return new_ids, new_known_ids
