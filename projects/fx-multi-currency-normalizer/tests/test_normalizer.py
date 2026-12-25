import unittest
from fx_norm.normalizer import convert_to_usd

class TestFxNormalizer(unittest.TestCase):
    def test_asof_decimal_conversion(self) -> None:
        rates = [
            {"currency": "CAD", "rate_date": "2026-12-01", "usd_per_unit": "0.72"},
            {"currency": "CAD", "rate_date": "2026-12-10", "usd_per_unit": "0.75"},
        ]
        res = convert_to_usd("100.00", "CAD", "2026-12-05", rates)
        self.assertEqual(res["usd_amount"], "72.00")
        self.assertEqual(res["rate_date"], "2026-12-01")
