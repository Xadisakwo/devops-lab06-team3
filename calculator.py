def add(a, b): 
    return a + b 
 
def subtract(a, b): 
    return a - b 
 
def multiply(a, b): 
    return a * b 
 
def divide(a, b): 
    if b == 0: 
        raise ValueError("ห้ามหารด้วยศูนย์") 
    return a / b 
 
def power(a, b): 
    return a ** b
def percent(part, whole):
    if whole == 0:
        raise ValueError("whole ต้องไม่เป็น 0")
    return part / whole * 100