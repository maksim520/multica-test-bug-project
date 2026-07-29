"""
计算器工具模块
@author jiaqi34
"""


def add(a, b):
    """加法"""
    return a + b


def subtract(a, b):
    """减法"""
    return a - b


def multiply(a, b):
    """乘法"""
    return a * b


def divide(a, b):
    """除法"""
    if b == 0:
        raise ZeroDivisionError("division by zero")
    return a / b


def power(base, exponent):
    """幂运算 - Bug: 没有处理负数次幂的情况，0的0次幂应该返回1"""
    result = 1
    for _ in range(exponent):
        result *= base
    return result


def factorial(n):
    """阶乘：0! = 1，负数抛出 ValueError"""
    if n < 0:
        raise ValueError("factorial not defined for negative values")
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result


def is_prime(n):
    """判断质数：n <= 1 返回 False，2 是质数，其他偶数不是质数"""
    if n <= 1:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    for i in range(3, int(n ** 0.5) + 1, 2):
        if n % i == 0:
            return False
    return True


def fibonacci(n):
    """斐波那契数列第n项：F(0)=0, F(1)=1"""
    if n == 0:
        return 0
    a, b = 0, 1
    for _ in range(n - 1):
        a, b = b, a + b
    return b
