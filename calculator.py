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

def factorial(n):
    if n < 0:
        raise ValueError("n ต้องไม่ติดลบ")
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result