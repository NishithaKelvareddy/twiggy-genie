# Twiggy Genie - Food Ordering Tools

restaurants = [
    {
        "id": 1,
        "name": "Spicy Hub",
        "cuisine": "Indian",
        "rating": 4.5
    },
    {
        "id": 2,
        "name": "Pizza Corner",
        "cuisine": "Italian",
        "rating": 4.2
    },
    {
        "id": 3,
        "name": "Veg Delight",
        "cuisine": "Vegetarian",
        "rating": 4.7
    }
]

def get_restaurants():
    return restaurants

def search_restaurants(query):
    query = query.lower()

    return [
        restaurant
        for restaurant in restaurants
        if query in restaurant["name"].lower()
        or query in restaurant["cuisine"].lower()
    ]
