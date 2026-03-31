from name_function import get_formatted_name

def test_first_name():
    """Do names like Janice Joplin work?"""
    formatted_name = get_formatted_name('janice','joplin')
    assert formatted_name == "Janice Joplin"
