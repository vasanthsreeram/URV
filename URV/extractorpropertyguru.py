import cloudscraper
import time
from bs4 import BeautifulSoup
import requests
global scraper

scraper = cloudscraper.create_scraper(
    browser={
        'custom': 'ScraperBot/1.0',
    },
    delay=10
)
url = "https://www.propertyguru.com.sg/property-for-sale?sort=date&order=desc"


def GetListings(soup):
    try:
        return soup.find(id="listings-container").find_all("div", {"class": "listing-card"},{"class": "listing-card-sale"})
    except:
        return None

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


def ExtractAttribute(url):
    try:
        soup = BeautifulSoup(scraper.get(url).text, 'html.parser')
        title = str(soup.find_all('h1', attrs={'class': 'h2 text-transform-none'})[0].string)
        price = soup.find_all('span',attrs={'class': 'element-label price'})[0]['content']
        image_url = soup.find_all('span', attrs={'class': 'gallery-item image'})[0].find('img')['src']
        values = soup.find_all('td', attrs={'class': 'value-block'})
        rooms = str(soup.find_all('span', attrs={'itemprop': 'numberOfRooms'})[0].string)
        property_type = str(values[0].string)
        SQFT = str(values[2].string)
        SQFT = SQFT.split(' ')[0]
        print(property_type, rooms, price, SQFT)
        if property_type == "Condominium For Sale" and float(rooms)>=3 and float(price)<=1200000 and float(SQFT) >= 1250:
            requests.get("https://api.telegram.org/bot5140427748:AAFx3EzkpicLFexOzVT2FPzIdrWXbyrrZEY/sendPhoto?chat_id=" + '-628888373' + "&photo=" + image_url + "&caption=$" +str(price) +'\n'+title+'\n'+url)
    except:
        pass