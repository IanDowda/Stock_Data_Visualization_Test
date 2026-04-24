import unittest
from app import (
    validate_symbol,
    validate_chart_type,
    validate_time_series,
    validate_date,
    validate_date_range
)

class TestInputValidation(unittest.TestCase):

    def test_valid_symbol(self):
        self.assertTrue(validate_symbol("AAPL"))
        self.assertTrue(validate_symbol("GOOG"))
    
    def test_invalid_symbol(self):
        self.assertFalse(validate_symbol("aapl"))
        self.assertFalse(validate_symbol("AAPL123"))
        self.assertFalse(validate_symbol("AAAAAAAA"))

    def test_valid_chart_type(self):
        self.assertTrue(validate_chart_type("1"))
        self.assertTrue(validate_chart_type("2"))

    def test_invalid_chart_type(self):
        self.assertFalse(validate_chart_type("3"))
        self.assertFalse(validate_chart_type("bar"))

    def test_valid_time_series(self):
        self.assertTrue(validate_time_series("1"))
        self.assertTrue(validate_time_series("4"))

    def test_invalid_time_series(self):
        self.assertFalse(validate_time_series("0"))
        self.assertFalse(validate_time_series("5"))

    def test_valid_date(self):
        self.assertTrue(validate_date("2023-01-01"))

    def test_invalid_date(self):
        self.assertFalse(validate_date("01-01-2023"))
        self.assertFalse(validate_date("2023/01/01"))

    def test_valid_date_range(self):
        self.assertTrue(validate_date_range("2023-01-01", "2023-12-31"))

    def test_invalid_date_range(self):
        self.assertFalse(validate_date_range("2023-12-31", "2023-01-01"))

if __name__ == "__main__":
    unittest.main()

