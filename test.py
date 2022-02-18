from pymongo import MongoClient
uri = "mongodb+srv://cluster0.cvl9b.mongodb.net/myFirstDatabase?authSource=%24external&authMechanism=MONGODB-X509&retryWrites=true&w=majority"
client = MongoClient(uri,
                     tls=True,
                     tlsCertificateKeyFile='name.pem')
db = client['Samples']
collection = db['Customer']
for i in collection.find({"$and": [{"Clients.Combination.Price.Minimum": { "$not": { "$gt": 710000 } }}, {"Clients.Combination.Price.Maximum": { "$not": { "$lt": 710000 } }}]}):
    print(i)