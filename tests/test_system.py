import pytest
from src.hotel import Hotel
from src.customer import Customer
from src.reservation import Reservation

def test_create_hotel():
    h=Hotel("H1","Hotel1","CDMX",5,5,5)
    assert h.name=="Hotel1"

def test_negative_rooms():
    with pytest.raises(ValueError):
        Hotel("H2","Bad","CDMX",-1,5,5)

def test_invalid_email():
    with pytest.raises(ValueError):
        Customer("C1","Juan","bademail")

def test_invalid_room_type():
    with pytest.raises(ValueError):
        Reservation("R1","C1","H1","vip",2)

def test_invalid_nights():
    with pytest.raises(ValueError):
        Reservation("R2","C1","H1","standard",0)

def test_total_cost():
    r=Reservation("R3","C1","H1","deluxe",2)
    assert r.total_cost==400