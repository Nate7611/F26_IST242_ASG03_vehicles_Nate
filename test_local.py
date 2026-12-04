import pytest
from manufacturer import Manufacturer
from auto_model import AutoModel
from sedan import Sedan
from truck import Truck
from garage import Garage


class TestManufacturer:
    def test_manufacturer_init(self):
        manufacturer = Manufacturer("Ford", "USA")
        assert manufacturer._name == "Ford"
        assert manufacturer._country == "USA"

    def test_manufacturer_getters(self):
        manufacturer = Manufacturer("Honda", "Japan")
        assert manufacturer.name == "Honda"
        assert manufacturer.country == "Japan"


class TestSedanLocal:
    def test_sedan_has_four_wheels(self):
        s = Sedan(Manufacturer("Honda", "Japan"), AutoModel("Civic", False, [1996]), 28.0)
        assert s.number_of_wheels() == 4

    def test_sedan_str_format(self):
        s = Sedan(Manufacturer("Honda", "Japan"), AutoModel("Civic", False, [1996]), 28.0)
        assert str(s).startswith("(Honda, Japan)")


class TestTruckLocal:
    def test_dually_wheels(self):
        t = Truck(Manufacturer("Toyota", "Japan"), AutoModel("Tundra", False, [1987]), 30.0, True)
        assert t.number_of_wheels() == 6

    def test_default_wheels(self):
        t = Truck(Manufacturer("Ford", "USA"), AutoModel("F150", True, [2020]), 20.0)
        assert t.number_of_wheels() == 4
        assert t.is_dually is False


class TestComparisonLocal:
    def test_ge_le(self):
        old = Sedan(Manufacturer("A", "B"), AutoModel("X", False, [1990]), 20.0)
        new = Truck(Manufacturer("C", "D"), AutoModel("Y", True, [2020]), 20.0)
        assert old <= new
        assert new >= old

    def test_compare_to_non_vehicle(self):
        old = Sedan(Manufacturer("A", "B"), AutoModel("X", False, [1990]), 20.0)
        assert old != "not a vehicle"


class TestGarageLocal:
    def test_str_empty_garage(self):
        assert str(Garage()) == ""

    def test_sort_is_stable_for_same_year(self):
        g = Garage()
        a = Sedan(Manufacturer("A", "X"), AutoModel("First", False, [2000]), 20.0)
        b = Truck(Manufacturer("B", "X"), AutoModel("Second", False, [2000]), 20.0)
        g.add_vehicle(a)
        g.add_vehicle(b)
        g.sort_by_release_year()
        assert g.vehicles[0].model.name == "First"