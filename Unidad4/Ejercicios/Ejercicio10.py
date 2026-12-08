"""Convertir gardos Celsius a Fahrenheit"""
import unittest
def celsius_a_Fahrenheit(celsius):
    return celsius * 9 / 5
class PruebaTemperatura(unittest.TestCase):
    def test_cero_grados(self):
        self.assertEqual(celsius_a_Fahrenheit(0),32)
    def test_temperatura_decimal(self):
        self.assertAlmostEqual(celsius_a_Fahrenheit(37,2),98.96)
