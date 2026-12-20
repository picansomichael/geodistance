import math


# City database
cities = {
    "washington": (38.9072, -77.0369),
    "new york": (40.7128, -74.0060),
    "bangkok": (13.7563, 100.5018),
    "london": (51.5074, -0.1278),
    "paris": (48.8566, 2.3522),
    "tokyo": (35.6762, 139.6503),
    "sydney": (-33.8688, 151.2093)
}


# Destination trivia
fun_facts = {
    "washington": "Washington, DC is not part of any US state.",
    "new york": "New York City is made up of five boroughs.",
    "bangkok": "The Chao Phraya River runs through Bangkok.",
    "london": "London was founded by the Romans as Londinium.",
    "paris": "The Eiffel Tower was built for the 1889 World's Fair.",
    "tokyo": "Tokyo was formerly known as Edo.",
    "sydney": "Sydney is not the capital of Australia. Canberra is!"
}


# Validate geographic coordinates
def get_coordinate(prompt, minimum, maximum):
    while True:
        try:
            value = float(input(prompt))

            if minimum <= value <= maximum:
                return value

            print(f"Enter a value between {minimum} and {maximum}.")

        except ValueError:
            print("Please enter a valid number.")


# Look up city coordinates
def get_city(prompt):
    while True:
        city = input(prompt).lower().strip()

        if city in cities:
            latitude, longitude = cities[city]
            return city, latitude, longitude

        print("City not found. Please try again.")


# Calculate great-circle distance
def calculate_distance(lat1, lon1, lat2, lon2):

    # Convert degrees to radians
    lat1_rad = math.radians(lat1)
    lon1_rad = math.radians(lon1)
    lat2_rad = math.radians(lat2)
    lon2_rad = math.radians(lon2)

    # Calculate coordinate differences
    delta_lat = lat2_rad - lat1_rad
    delta_lon = lon2_rad - lon1_rad

    # Earth's mean radius in kilometers
    earth_radius = 6371

    # Haversine formula
    a = (
        math.sin(delta_lat / 2) ** 2
        + math.cos(lat1_rad)
        * math.cos(lat2_rad)
        * math.sin(delta_lon / 2) ** 2
    )

    # Protect against floating-point rounding errors
    a = max(0, min(1, a))

    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))

    distance_km = earth_radius * c

    return distance_km


# Main program
print("Welcome to GeoDistance!")
print("Calculate the distance between two locations.")

print("\n1. Enter coordinates manually")
print("2. Search by city name")

choice = input("\nSelect an option: ")

while choice not in ("1", "2"):
    print("Invalid selection.")
    choice = input("Select an option: ")


# Manual coordinate mode
if choice == "1":

    print("\nStarting Location")

    lat1 = get_coordinate("Enter latitude: ", -90, 90)
    lon1 = get_coordinate("Enter longitude: ", -180, 180)

    print("\nDestination")

    lat2 = get_coordinate("Enter latitude: ", -90, 90)
    lon2 = get_coordinate("Enter longitude: ", -180, 180)


# City lookup mode
elif choice == "2":

    print("\nAvailable cities:")

    for city in cities:
        print(city.title())

    start_city, lat1, lon1 = get_city("\nEnter starting city: ")
    destination_city, lat2, lon2 = get_city("Enter destination city: ")


# Calculate distances
distance_km = calculate_distance(lat1, lon1, lat2, lon2)
distance_miles = distance_km * 0.621371


# Display results
print("\nDistance Results")
print("------------------------------")

if choice == "2":
    print(f"From: {start_city.title()}")
    print(f"To: {destination_city.title()}")

print(f"Starting coordinates: {lat1}, {lon1}")
print(f"Destination coordinates: {lat2}, {lon2}")
print(f"Kilometers: {distance_km:,.2f}")
print(f"Miles: {distance_miles:,.2f}")
print("------------------------------")


# Destination fun fact
if choice == "2":

    answer = input(
        "\nWould you like to know a fun fact about your destination? (y/n): "
    ).lower().strip()

    if answer in ("yes", "y"):
        fact = fun_facts.get(destination_city, "No fun fact available yet!")
        print(f"\nDid you know? {fact}")


# Farewell message
print("\nThanks for exploring with GeoDistance!")
print("Safe travels!")
