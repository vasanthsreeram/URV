import cloudscraper
import time
from bs4 import BeautifulSoup



scraper = cloudscraper.create_scraper() 

scraper = cloudscraper.create_scraper(
    browser={
        'custom': 'ScraperBot/1.0',
    },
    delay=10
)

counter = 1

known_ids = {}


while True:
    time.sleep(3)
    soup = BeautifulSoup(scraper.get("https://www.propertyguru.com.sg/property-for-sale?sort=date&order=desc").text, 'html.parser')

    listings = BeautifulSoup(str(soup.find(id="listings-container")), 'html.parser').find_all("div", {"class": "listing-card"},{"class": "listing-card-sale"})


    for items in listings:
        items = BeautifulSoup(str(items),'html.parser')
        listing_id = [item['data-listing-id'] for item in items.find_all('div', attrs={'data-listing-id' : True})][0]
        link = [item["href"] for item in items.find_all("a",attrs={"class":"nav-link"})][0]

        if listing_id not in known_ids:
            known_ids[listing_id] = link
            print("item",counter,listing_id,link)
        counter+=1


    print(known_ids)


 


