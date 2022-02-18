from pymongo import MongoClient
uri = "mongodb+srv://cluster0.cvl9b.mongodb.net/myFirstDatabase?authSource=%24external&authMechanism=MONGODB-X509&retryWrites=true&w=majority"
client = MongoClient(uri,
                     tls=True,
                     tlsCertificateKeyFile='name.pem')
db = client['Samples']
collection = db['Customer']
conditions = []
#conditions.append({"Clients.Combination.Property Type": {"$elemMatch": {"$in": ["HDB", 'Landed']}}})  # Property Type Check
#conditions.append({"Clients.Combination.New Project": {"$eq": True}})  # New Project Check 
#conditions.append({"Clients.Combination.Price.Minimum": { "$not": { "$gt": 710000 } }}, {"Clients.Combination.Price.Maximum": { "$not": { "$lt": 710000 } }})  # Price Check
#conditions.append({"Clients.Combination.Floor Size.Minimum": { "$not": { "$gt": 710000 } }}, {"Clients.Combination.Floor Size.Maximum": { "$not": { "$lt": 710000 } }})  # Floor Size Check
#conditions.append({"Clients.Combination.PSF.Minimum": { "$not": { "$gt": 710000 } }}, {"Clients.Combination.PSF.Maximum": { "$not": { "$lt": 710000 } }})  # PSF Price check
#conditions.append({"Clients.Combination.Tenure": {"$elemMatch": {"$in": ["Jai Ho"]}}})  # Tenure Type Check
for i in collection.find({"$and": conditions}):
    print(i)
