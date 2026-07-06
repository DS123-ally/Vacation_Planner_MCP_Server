from server.services.places_service import get_tourist_places
from server.services.hotels_service import search_hotels

def run_tests():
    city = "Paris"
    print("Testing Places service for:", city)
    places = get_tourist_places(city)
    print("Places result:", places)

    print("\nTesting Hotels service for:", city)
    hotels = search_hotels(city)
    print("Hotels result:", hotels)

if __name__ == '__main__':
    run_tests()
