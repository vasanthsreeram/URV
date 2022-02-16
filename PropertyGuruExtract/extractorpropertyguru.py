import cloudscraper
import time
from bs4 import BeautifulSoup
import requests
from pymongo import MongoClient
import os
global scraper, client

uri = "mongodb+srv://cluster0.cvl9b.mongodb.net/myFirstDatabase?authSource=%24external&authMechanism=MONGODB-X509&retryWrites=true&w=majority"
print(os.getcwd())
client = MongoClient(uri,
                     tls=True,
                     tlsCertificateKeyFile='name.pem')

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


def ExtractAttribute(url):
    global client
    soup = BeautifulSoup(scraper.get(url).text, 'html.parser')
    title = str(soup.find_all('h1', attrs={'class': 'h2 text-transform-none'})[0].string)
    price = soup.find_all('span',attrs={'class': 'element-label price'})[0]['content']
    image_url = soup.find_all('span', attrs={'class': 'gallery-item image'})[0].find('img')['src']
    values = soup.find_all('td', attrs={'class': 'value-block'})
    bedrooms = str(soup.find_all('span', attrs={'itemprop': 'numberOfRooms'})[0].string)
    bathrooms = str(soup.find_all('div', attrs={'class': 'property-info-element baths'})[0].find_all('span', attrs={'class': 'element-label'})[0].string)
    sqft = str(values[2].string).split(' ')[0]
    psf = str(values[5].string)[3:-3]
    housing = str(values[0].string)
    property_type_extract = soup.find_all('span', attrs={'itemprop': 'name'})[1].string
    property_type = ""
    if "Landed House" in property_type_extract:
        property_type = 'Landed'
    elif "HDB Estates" in property_type_extract:
        property_type = 'HDB'
    else:
        property_type = 'Condominium'
    postal_code = soup.find_all('span', attrs={'itemprop': 'postalCode'})[0].string
    tenure = str(values[1].string)
    furnishing_level = str(values[6].string)
    floor_level = str(values[8].string)
    top = str(values[7].string)
    listing_to_transmit = {}
    listing_to_transmit['Status'] = 'For Sale'
    listing_to_transmit['Title'] = title[17:]
    listing_to_transmit['URL'] = url
    listing_to_transmit['Image URL'] = image_url
    listing_to_transmit['Property Type'] = property_type
    listing_to_transmit['Price'] = price
    listing_to_transmit['Bedrooms'] = bedrooms
    listing_to_transmit['Bathrooms'] = bathrooms
    listing_to_transmit['Tenure'] = tenure
    listing_to_transmit['Floor Size'] = sqft
    listing_to_transmit['Floor Level'] = floor_level
    listing_to_transmit['Furnishing Level'] = furnishing_level
    listing_to_transmit['PSF'] = psf
    listing_to_transmit['Build Year'] = top
    if top == 'N/A':
        right = top
    else:
        right = (lambda : float(time.strftime("%Y"))<=float(top))()
    listing_to_transmit['New Project'] = right
    listing_to_transmit['Postal Code'] = postal_code
    db = client['Samples']
    collection = client['guru']
    collection.insert_one(listing_to_transmit)
