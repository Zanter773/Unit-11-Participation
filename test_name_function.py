from name_function import get_formatted_name

def test_first_name():
    """Do names like Janice Joplin work?"""
    formatted_name = get_formatted_name('janice','joplin')
    assert formatted_name == "Janice Joplin"

def test_first_last_middle_name():
    """Do names like Wolfgang Amadeus Mozart work?"""
    formatted_name = get_formatted_name('Wolfgang','MOzart', 'Amadeus')
    assert formatted_name == "Wolfgang Amadeus Mozart"
