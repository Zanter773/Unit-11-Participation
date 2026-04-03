from city_functions import city_location

def test_city_location():
    """Does Santiago, Chile Work?"""
    formatted_city = city_location('santiago', 'chile')
    assert formatted_city == "Santiago, Chile"

def test_city_population():
    """Does Santiago, Chile with a population of 5000000 work?"""
    formatted_city = city_location('santiago', 'chile', '5000000')
    assert formatted_city == "Santiago, Chile - Population 5000000"