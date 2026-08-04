import unittest

def add(a,b):
    return a+b

def divide(a,b):
    if b == 0:
        raise ValueError("Cannot divide by Zero!")
    return a/b

def is_palindrome(text):
    cleaned = text.lower().replace(" ","")
    return cleaned == cleaned[::-1]

print(add(5,5))
print(divide(7,3))
print(is_palindrome("abba abaa"))

class TestMathFunctions(unittest.TestCase):
    def test_add_positive_numbers(self):
        self.assertEqual(add(3,3),6)  # if 3+3 != 6 then it will show test failed

    def test_add_negative_numbers(self):
        self.assertEqual(add(-7,-3),-10)  # if (-7)+(-3) != -10 then it will show test failed

    def test_divide_normal(self):
        self.assertEqual(divide(15,3),5)

    def test_divide_by_zero_raises_error(self):
        with self.assertRaises(ValueError):
            divide(5,0)

    def test_palindrome_true(self):
        self.assertTrue(is_palindrome("madam"))
        self.assertTrue(is_palindrome("nurses run"))

    def test_palindrome_false(self):
        self.assertFalse(is_palindrome("python"))

    def test_palindrome_empty(self):
        self.assertTrue(is_palindrome(""))

    def test_palindrome_spaces(self):
        self.assertTrue(is_palindrome("nurses run"))


if __name__ == "__main__":
    unittest.main(verbosity=2,exit=False)  # verbosity determines the level of detail displayed

