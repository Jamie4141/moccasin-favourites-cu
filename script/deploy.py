from src import favourites
from moccasin.boa_tools import VyperContract
from moccasin.config import get_active_network


def deploy_favourites() -> VyperContract:
    favourites_contract: VyperContract = favourites.deploy()


    starting_number: int = favourites_contract.retrieve()
    print(f"The starting no is: {starting_number}")

    favourites_contract.store(1229)
    ending_number: int = favourites_contract.retrieve()
    print(f"The ending no is: {ending_number}")
    
    active_network = get_active_network()
    if active_network.has_explorer():
        result = active_network.moccasin_verify(favourites_contract)
        result.wait_for_verification()

    return favourites_contract

def moccasin_main() -> VyperContract:
    deploy_favourites()

