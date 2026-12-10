from src.manager import Manager
from src.models import Parameters


def test_total_due_pln():
    parameters = Parameters()
    manager = Manager(parameters)
    apartment_settlement = manager.get_settlement("apart-polanka",2025,1)
    tenants_settlements = manager.create_tenants_settlements(apartment_settlement)
    total_due = 0.0
    for tenant_settlement in tenants_settlements:
        total_due += tenant_settlement.total_due_pln

    assert apartment_settlement.total_due_pln == total_due


