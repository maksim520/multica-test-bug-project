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
    return a / b


def power(base, exponent):
    """幂运算"""
    result = 1
    for _ in range(exponent):
        result *= base
    return result


def factorial(n):
    """阶乘 - 修复：处理负数输入抛出ValueError，0的阶乘返回1"""
    if n < 0:
        raise ValueError("阶乘不接受负数")
    if n == 0:
        return 1
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result


def is_prime(n):
    """判断质数 - 修复：排除小于2的数，正确处理偶数和奇数"""
    if n < 2:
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
    """斐波那契数列第n项 - 修复：处理n=0和n=1的边界情况"""
    if n == 0:
        return 0
    if n == 1:
        return 1
    a, b = 0, 1
    for _ in range(n - 1):
        a, b = b, a + b
    return b
