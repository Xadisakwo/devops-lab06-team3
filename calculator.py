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

def maximum(numbers):
    if len(numbers) == 0:
        raise ValueError("ต้องมีตัวเลขอย่างน้อย 1 ตัว")
    return max(numbers)

def percent(part, whole):
    if whole == 0:
        raise ValueError("whole ต้องไม่เป็น 0")
    return part / whole * 100

def average(numbers):
 if len(numbers) == 0:
  raise ValueError("ต้องมีตัวเลขอย่างน้อย 1 ตัว")
 return sum(numbers) / len(numbers)

def factorial(n):
    if n < 0:
        raise ValueError("n ต้องไม่ติดลบ")
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result

def add(a, b):
 """คืนผลบวกของ a และ b"""
 return a + b  # พิมพ์เกินโดยไม่ตั้งใจ (ตามการ์ด)

def square(a):
 return multiply(a, a)