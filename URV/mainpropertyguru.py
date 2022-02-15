# This code keeps on getting new listings from PropertyGuru.com and displays the URL of new lisitings and the respective ids in a dictionary.
from os import lstat
import cloudscraper
import time
import threading
from bs4 import BeautifulSoup
from extractorpropertyguru import *
 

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
    while True: 
        if type(listings) == list:
            if len(listings) == 0:
                soup = BeautifulSoup(scraper.get(url).text, 'html.parser')
                listings = GetListings(soup)
            else:
                break
        elif listings == None:
            soup = BeautifulSoup(scraper.get(url).text, 'html.parser')
            listings = GetListings(soup)
        else:
            break
    new_ids, known_ids = NewListings(listings, known_ids)
    threads = []
    for i in new_ids:
        thread = threading.Thread(
            target=ExtractAttribute,
            args=[new_ids[i]]
        )
        thread.start()
        threads.append(thread)
    for thread in threads:
        thread.join()
