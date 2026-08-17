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
    """除法 - Bug: 没有处理除零的情况"""
    return a / b


def power(base, exponent):
    """幂运算 - Bug: 没有处理负数次幂的情况，0的0次幂应该返回1"""
    result = 1
    for _ in range(exponent):
        result *= base
    return result


def factorial(n):
    """阶乘 - Bug: 没有处理负数输入，也没处理0的阶乘（应该返回1）"""
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result


def is_prime(n):
    """判断质数 - Bug: 1和负数没有排除，2的判断也有问题"""
    if n % 2 == 0:
        return True
    for i in range(3, n, 2):
        if n % i == 0:
            return False
    return True


def fibonacci(n):
    """斐波那契数列第n项（0-indexed: fib(0)=0, fib(1)=1）"""
    if n < 0:
        raise ValueError("n must be non-negative")
    if n == 0:
        return 0
    if n == 1:
        return 1
    a, b = 0, 1
    for _ in range(n - 1):
        a, b = b, a + b
    return b
