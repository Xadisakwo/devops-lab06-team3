import pytest 


from calculator import add, subtract, multiply, divide, power ,average,percent,factorial,maximum


 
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

def test_percent():
    assert percent(25, 200) == 12.5
    with pytest.raises(ValueError):
        percent(1, 0)


def test_average():
 assert average([2, 4, 6]) == 4
 with pytest.raises(ValueError):
  average([])    

def test_factorial():
    assert factorial(5) == 120
    assert factorial(0) == 1
    with pytest.raises(ValueError):
        factorial(-1)

