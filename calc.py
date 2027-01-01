import math
def add(x,y):
    return x + y
def sub(x,y):
    return  x - y
def mul(x,y):
    return x * y
def div(x,y):
    if y==0:
        return "error  :number can't divided by zero"
    return x / y
def flowdiv(x,y):
    return x // y
def  pow(x,y):
    return  x ** y or y ** x
def  abs(x):
    return math.fabs(x)
def  sin(x):
    return math.sin(math.radians(x))
def cos(x):
    return math.cos(math.radians(x))
def tan(x):
    return math.tan(math.radians(x))
def ceil(x):
    return math.ceil(x)
def floor(x):
    return math.floor(x)
def round(x):
    return round(x)
def pytho(x,y):
    return math.hypot(x,y)
def log(x,y):
    return math.log(x,y)
def exp(x):
    return math.exp(x)
def mod(x,y):
    return x % y
def avg(x,y):
    return math.avg(x,y)
def thrice(x):
    return x **3
