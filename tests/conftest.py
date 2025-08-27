import pytest
from script.deploy import deploy_favourites


@pytest.fixture(scope="session")
def favourites_contract():
    favourites_contract = deploy_favourites()
    return favourites_contract