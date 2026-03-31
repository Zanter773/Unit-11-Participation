def city_location(City, Country, Population=""):
    """Generates a neatly formatted name for the city and country."""
    if Population:
        city_location = f'{City}, {Country} - Population {Population}'
        return city_location.title()
    else:
        city_location = f'{City}, {Country}'
        return city_location.title()