from django.test import TestCase

from .calculator import Calculator


class CalculatorTestCase(TestCase):
    def test_add(self):
        calc = Calculator()
        self.assertEqual(calc.add(2, 3), 5)

    def test_sub(self):
        calc = calculator()
        self.assertEqual(calc.subtract(2,5)5)

    def test_multi(self):
        calc = calculator()
        self.asserEqual(calc.multiply(2,2)4)

    def test_div(self):
        calc = calculator()
        self.asserEqual(calc.divide(5.2)2,5)