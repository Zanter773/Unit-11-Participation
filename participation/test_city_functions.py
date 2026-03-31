from city_functions import city_location

def test_city_location():
    """Does Santiago, Chile Work?"""
    formatted_city = city_location('santiago', 'chile')
    assert formatted_city == "Santiago, Chile"