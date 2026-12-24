import pytest 
from calculator import add, subtract, multiply, divide, power, maximum
 
def test_add(): 
    assert add(2, 3) == 5 
    assert add(-1, 1) == 0 
 
def test_subtract(): 
    assert subtract(5, 3) == 2 
 
def test_divide(): 
    assert divide(6, 3) == 2 
 
def test_divide_by_zero(): 
    with pytest.raises(ValueError): 
        divide(1, 0) 
 
def test_multiply(): 
    assert multiply(4, 3) == 12 
 
def test_power(): 
    assert power(2, 3) == 8

def test_maximum():
    assert maximum([3, 9, 4]) == 9

    with pytest.raises(ValueError):
        maximum([]) 