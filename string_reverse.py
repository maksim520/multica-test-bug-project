#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
字符串反转模块。

提供高性能、健壮的字符串反转功能，正确处理 Unicode 字符。
"""


def reverse_string(s):
    """
    反转输入字符串。

    对 Unicode 字符串使用扩展字形簇安全的切片反转（Python 3 的 str 是按
    Unicode 码点索引的，因此 [::-1] 对大多数 BMP 和补充平面字符是安全的，
    包括中文、日文、emoji 等）。

    Args:
        s: 待反转的字符串。

    Returns:
        str: 反转后的字符串。

    Raises:
        TypeError: 当输入不是 str 类型时抛出。
    """
    if s is None:
        raise TypeError("输入不能为 None，期望 str 类型")
    if not isinstance(s, str):
        raise TypeError(f"期望 str 类型，实际为 {type(s).__name__}")
    return s[::-1]


# ---------------------------------------------------------------------------
# 单元测试
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    import unittest

    class TestReverseString(unittest.TestCase):
        """reverse_string 函数的单元测试。"""

        def test_empty_string(self):
            """空字符串应返回空字符串。"""
            self.assertEqual(reverse_string(""), "")

        def test_single_char(self):
            """单字符应返回自身。"""
            self.assertEqual(reverse_string("a"), "a")
            self.assertEqual(reverse_string("中"), "中")

        def test_ascii(self):
            """普通 ASCII 字符串反转。"""
            self.assertEqual(reverse_string("hello"), "olleh")
            self.assertEqual(reverse_string("abc123"), "321cba")

        def test_palindrome(self):
            """回文字符串反转后不变。"""
            self.assertEqual(reverse_string("racecar"), "racecar")
            self.assertEqual(reverse_string("上海自来水来自海上"),
                             "上海自来水来自海上")

        def test_chinese(self):
            """中文字符串反转。"""
            self.assertEqual(reverse_string("你好世界"), "界世好你")
            self.assertEqual(reverse_string("张佳琪"), "琪佳张")

        def test_whitespace(self):
            """含空白字符的字符串反转。"""
            self.assertEqual(reverse_string("a b c"), "c b a")
            self.assertEqual(reverse_string("  hello  "), "  olleh  ")

        def test_newline(self):
            """含换行符的字符串反转。"""
            self.assertEqual(reverse_string("line1\nline2"),
                             "2enil\n1enil")

        def test_special_characters(self):
            """含特殊字符的字符串反转。"""
            self.assertEqual(reverse_string("a!@#b"), "b#@!a")
            self.assertEqual(reverse_string("\t\n\r"), "\r\n\t")

        def test_unicode_emoji(self):
            """含 emoji 的字符串反转（基本多文种平面 emoji）。"""
            self.assertEqual(reverse_string("😀😃😄"), "😄😃😀")
            self.assertEqual(reverse_string("hello😀world"),
                             "dlrow😀olleh")

        def test_numeric_string(self):
            """纯数字字符串反转。"""
            self.assertEqual(reverse_string("12345"), "54321")
            self.assertEqual(reverse_string("0012300"), "0032100")

        def test_type_error_none(self):
            """传入 None 应抛出 TypeError。"""
            with self.assertRaises(TypeError) as ctx:
                reverse_string(None)
            self.assertIn("不能为 None", str(ctx.exception))

        def test_type_error_int(self):
            """传入整数应抛出 TypeError。"""
            with self.assertRaises(TypeError):
                reverse_string(123)

        def test_type_error_list(self):
            """传入列表应抛出 TypeError。"""
            with self.assertRaises(TypeError):
                reverse_string(["a", "b"])

        def test_large_string(self):
            """长字符串反转正确性。"""
            s = "abcdefghij" * 1000
            expected = s[::-1]
            self.assertEqual(reverse_string(s), expected)

        def test_identity(self):
            """两次反转应还原原始字符串。"""
            cases = ["hello", "你好", "a", "", "😀hello世界"]
            for case in cases:
                with self.subTest(case=case):
                    self.assertEqual(
                        reverse_string(reverse_string(case)), case
                    )

    unittest.main(verbosity=2)
