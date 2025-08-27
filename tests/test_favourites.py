def test_starting_values(favourites_contract):
    assert favourites_contract.retrieve() == 1229

def test_can_change_values(favourites_contract):
    # Arrange
    # Act
    favourites_contract.store(441)

    # Assert
    assert favourites_contract.retrieve() == 441

def test_can_add_people(favourites_contract):
    # Arrange
    new_person = "JS"
    favourite_number = 41
    # Act
    favourites_contract.add_person(new_person, favourite_number)
    # Assert
    assert favourites_contract.list_of_people(0) == (favourite_number, new_person)

