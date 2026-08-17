"""
计算器测试用例 - 部分测试会失败，因为有bug
@author jiaqi34
"""
import pytest
from calculator import add, subtract, multiply, divide, power, factorial, is_prime, fibonacci


class TestAdd:
    def test_add_positive(self):
        assert add(2, 3) == 5

    def test_add_negative(self):
        assert add(-1, -1) == -2


class TestSubtract:
    def test_subtract(self):
        assert subtract(5, 3) == 2

    def test_subtract_negative(self):
        assert subtract(0, 5) == -5


class TestMultiply:
    def test_multiply(self):
        assert multiply(3, 4) == 12

    def test_multiply_zero(self):
        assert multiply(5, 0) == 0


class TestDivide:
    def test_divide(self):
        assert divide(10, 2) == 5

    def test_divide_by_zero(self):
        """这个测试会失败：divide没有处理除零"""
        with pytest.raises(ZeroDivisionError):
            divide(10, 0)


class TestPower:
    def test_power_positive(self):
        assert power(2, 3) == 8

    def test_power_zero_exponent(self):
        """任何数的0次幂应该是1"""
        assert power(5, 0) == 1


class TestFactorial:
    def test_factorial_5(self):
        assert factorial(5) == 120

    def test_factorial_0(self):
        """0的阶乘应该是1 - 这个会失败"""
        assert factorial(0) == 1

    def test_factorial_negative(self):
        """负数应该抛异常 - 这个会失败"""
        with pytest.raises(ValueError):
            factorial(-1)


class TestIsPrime:
    def test_is_prime_2(self):
        """2是质数 - 这个会失败"""
        assert is_prime(2) == True

    def test_is_prime_1(self):
        """1不是质数 - 这个会失败"""
        assert is_prime(1) == False

    def test_is_prime_7(self):
        assert is_prime(7) == True

    def test_is_prime_4(self):
        """4不是质数 - 这个会失败"""
        assert is_prime(4) == False


class TestFibonacci:
    def test_fibonacci_0(self):
        """fibonacci(0)应该是0 - 这个会失败"""
        assert fibonacci(0) == 0

    def test_fibonacci_1(self):
        """fibonacci(1)应该是1 - 这个会失败"""
        assert fibonacci(1) == 1

    def test_fibonacci_5(self):
        assert fibonacci(5) == 5

    def test_fibonacci_6(self):
        assert fibonacci(6) == 8

    def test_fibonacci_10(self):
        assert fibonacci(10) == 55
