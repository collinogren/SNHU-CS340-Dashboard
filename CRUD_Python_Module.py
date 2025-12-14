from operator import truediv

from pymongo import MongoClient
from bson.objectid import ObjectId


class AnimalShelter(object):
    """ CRUD operations for Animal collection in MongoDB """

    # Constructor for AnimalShelter which will also connect to the database
    # and define client, database, and collection fields.
    def __init__(self, user, password, host='localhost', port=27017, db='aac', col='animals'):
        # Initializing the MongoClient. This helps to access the MongoDB
        # databases and collections. This is hard-wired to use the aac
        # database, the animals collection, and the aac user.
        #
        # Connection Variables
        #
        USER = user
        PASS = password
        HOST = host
        PORT = port
        DB = db
        COL = col
        #
        # Initialize Connection
        #
        self.client = MongoClient('mongodb://%s:%s@%s:%d' % (USER, PASS, HOST, PORT))
        self.database = self.client['%s' % (DB)]
        self.collection = self.database['%s' % (COL)]

    # Create function to insert data into the database
    # Formal parameters: self (AnimalShelter), data (dictionary)
    def create(self, data):
        # Check that actual data was passed
        if data is not None:
            # Attempt to insert the data to the database. Result will capture the success status
            result = self.database.animals.insert_one(data)  # data should be dictionary
        else:
            # Early return if data is empty
            return False

        # Check if result exists and then check if the result status is acknowledged
        if result is not None and result.acknowledged:
            # If the insertion was successful, then return True
            return True
        else:
            # Otherwise return False
            return False

    # Read function to fetch all documents matching a query
    # Formal parameters: self (AnimalShelter), query (dictionary)
    def read(self, query, skip = None, limit = None):
        # Query the database and get the result
        if skip is None and limit is None: # If neither skip nor limit is given:
            result = self.collection.find(query)
        elif skip is None and limit is not None: # If only a limit is given:
            result = self.collection.find(query).limit(limit)
        elif skip is not None and limit is None: # If only a skip is given:
            result = self.collection.find(query).skip(skip)
        else: # If both a skip and a limit are given
            result = self.collection.find(query).skip(skip).limit(limit)

        # Check if there is data returned
        if result is not None:
            # If there was data from the query, then return it
            return list(result)
        else:
            # Otherwise, return an empty list
            return []

    # Update function to update all documents matching a query
    # Formal parameters: self (AnimalShelter), query (dictionary), data (dictionary)
    def update(self, query, data):
        # None guard for data
        if data is None:
            return 0 # return early if no data was passed

        # Update any matching documents with the passed data
        result = self.collection.update_many(query, {"$set": data})

        # Check for a positive result and return the quantity of documents changed
        if result is not None and result.acknowledged:
            return result.modified_count
        else:
            # Return 0 if there was an issue updating
            return 0

    # Delete function to delete all documents matching a query
    # Formal parameters: self (AnimalShelter), query (dictionary)
    def delete(self, query):
        # Delete documents that match a query
        result = self.collection.delete_many(query)

        # Check for a positive result and return the quantity of documents deleted
        if result is not None and result.acknowledged:
            return result.deleted_count
        else:
            # Return 0 if there was an issue deleting
            return 0
        
    def count(self, query):
        if query is None:
            return 0

        result = self.collection.count_documents(query)
        if result is None:
            return 0

        return result


# Animal class to store all data related an animal in the database
class Animal:

    # Constructor to instantiate a full Animal object with all required data
    def __init__(
            self,
            rec_num: int,
            age_upon_outcome: str,
            animal_id: str,
            animal_type: str,
            breed: str,
            color: str,
            date_of_birth: str,
            datetime: str,
            monthyear: str,
            name: str,
            outcome_subtype: str,
            outcome_type: str,
            sex_upon_outcome: str,
            location_lat: float,
            location_long: float,
            age_upon_outcome_in_weeks: float
    ):
        self.rec_num = rec_num
        self.age_upon_outcome = age_upon_outcome
        self.animal_id = animal_id
        self.animal_type = animal_type
        self.breed = breed
        self.color = color
        self.date_of_birth = date_of_birth
        self.datetime = datetime
        self.monthyear = monthyear
        self.name = name
        self.outcome_subtype = outcome_subtype
        self.outcome_type = outcome_type
        self.sex_upon_outcome = sex_upon_outcome
        self.location_lat = location_lat
        self.location_long = location_long
        self.age_upon_outcome_in_weeks = age_upon_outcome_in_weeks

    # Convert Animal object to dict
    # Formal parameters: self (Animal)
    def as_dict(self):
        return {
            "rec_num": self.rec_num,
            "age_upon_outcome": self.age_upon_outcome,
            "animal_id": self.animal_id,
            "animal_type": self.animal_type,
            "breed": self.breed,
            "color": self.color,
            "date_of_birth": self.date_of_birth,
            "datetime": self.datetime,
            "monthyear": self.monthyear,
            "name": self.name,
            "outcome_subtype": self.outcome_subtype,
            "outcome_type": self.outcome_type,
            "sex_upon_outcome": self.sex_upon_outcome,
            "location_lat": self.location_lat,
            "location_long": self.location_long,
            "age_upon_outcome_in_weeks": self.age_upon_outcome_in_weeks
        }