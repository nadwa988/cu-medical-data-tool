
import unittest
from validator import CSVValidator


class TestCSVValidator(unittest.TestCase):

    def setUp(self):
        self.validator = CSVValidator()

    def test_valid_headers(self):
        headers = ["batch_id","timestamp","reading1","reading2","reading3",
                   "reading4","reading5","reading6","reading7","reading8",
                   "reading9","reading10"]
        self.assertTrue(self.validator.validate_headers(headers))

    def test_invalid_headers(self):
        headers = ["batch","timestamp","reading1"]
        self.assertFalse(self.validator.validate_headers(headers))
    
    def test_duplicate_batch_id(self):
        batch_ids = set()
        self.assertTrue(self.validator.validate_row(["1","14:01:04","5.0"], batch_ids))
        self.assertFalse(self.validator.validate_row(["1","14:01:05","4.5"], batch_ids))

    def test_invalid_value_range(self):
        self.assertFalse(self.validator.validate_row(
            ["2","14:01:04","10.5"], set()
        ))

    def test_invalid_row_length(self):
        self.assertFalse(self.validator.validate_row(
            ["1","14:01:04"], set()
        ))

if __name__ == "__main__":
    unittest.main()
