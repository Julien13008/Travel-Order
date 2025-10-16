from typing import List
from geopy.geocoders import Nominatim
from geopy.exc import GeocoderTimedOut
import json
import csv
from tqdm import tqdm

def parse_line(row):
    # Create a dictionary with the column names as keys based on the CSV structure
    return {
        'id': row['CODE_UIC'],
        'name': row['LIBELLE'],
        'lat': float(row['Y_WGS84']) if row['Y_WGS84'] else None,
        'lon': float(row['X_WGS84']) if row['X_WGS84'] else None,
    }

# Reading the CSV file instead of a txt file
with open('students_project/data_sncf/liste-des-gares.csv', mode='r', encoding='utf-8-sig') as file:
    reader = csv.DictReader(file, delimiter=';')
    parsed_data = [parse_line(row) for row in reader]

# Verifying the parsed data
geolocator = Nominatim(user_agent="my_app")

def get_location_info(latitude, longitude):
    try:
        print(latitude, longitude)
        if latitude == 0.0 and longitude == 0.0:
            return None
        location = geolocator.reverse(f"{latitude}, {longitude}", exactly_one=True)
        address = location.raw['address']

        city = address.get('city', '')
        town = address.get('town', '')
        village = address.get('village', '')
        suburb = address.get('suburb', '')
        district = address.get('district', '')
        country = address.get('country', '')
        
        return {
            'city': city,
            'town': town,
            'village': village,
            'suburb': suburb,
            'district': district,
            'country': country
        }
    
    except GeocoderTimedOut:
        print("Geocoding request timed out.")
        return None, None, None
    
def get_city_country(latitude, longitude):
    info = get_location_info(latitude, longitude)
    
    if info:
        location = ""
        if info['city']:
            location = info['city']
        elif info['town']:
            location = info['town']
        elif info['village']:
            location = info['village']
        
        if location:
            return location
        else:
            return "Unable to determine location"
    else:
        return "Geocoding request timed out"

class DataObject:
    def __init__(self, name: str, location: str, latitude: float, longitude: float):
        self.name = name
        self.location = location
        self.latitude = latitude
        self.longitude = longitude

def create_data_objects(parsed_data: List[dict]) -> List[DataObject]:
    total = len(parsed_data)
    data_objects = []
    
    for i, data in enumerate(parsed_data):
        location = get_city_country(data['lat'], data['lon'])
        data_objects.append(DataObject(data['name'], location, data['lat'], data['lon']))
        
        # Calculate percentage and print progress with index
        percentage = ((i + 1) / total) * 100
        print(f"Processing item {i + 1}/{total}: {percentage:.2f}% complete")
    
    return data_objects

def data_object_to_dict(obj: DataObject) -> dict:
    return {
        'name': obj.name,
        'location': obj.location,
        'latitude': obj.latitude,
        'longitude': obj.longitude,
    }

def save_to_file(filename: str, data: List[dict], total_items: int):
    def progress_callback(iteration):
        percentage = int((iteration / total_items) * 100)
        print(f"\rSaving data... {percentage}% Complete", end="")

    with open(filename, 'w', encoding='utf-8') as f:
        for i, item in enumerate(tqdm(data, total=len(data), desc="Processing items")):
            json.dump(item, f, ensure_ascii=False)
            f.write(',\n')
            progress_callback(i + 1)

# Assuming parsed_data is already defined
data_objects = create_data_objects(parsed_data)

# Convert DataObjects to dictionaries
data_dicts = [data_object_to_dict(obj) for obj in data_objects]

# Define the filename
filename = 'data_objects.json'

# Calculate total items
total_items = len(data_dicts)

# Save the data to a file with progress bar
save_to_file(filename, data_dicts, total_items)

print(f"\nData saved to {filename}")
