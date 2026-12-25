import unittest

from odcs_parser.parser import parse_odcs_subset


class TestOdcsParser(unittest.TestCase):
    def test_parses_owner_sla_and_columns(self) -> None:
        sample = (
            "contract: orders_v1\n"
            "owner: data-platform\n"
            "columns:\n"
            "  - name: order_id\n"
            "    type: string\n"
            "  - name: amount_usd\n"
            "    type: float\n"
        )
        doc = parse_odcs_subset(sample)
        self.assertEqual(doc["owner"], "data-platform")
        self.assertEqual(len(doc["columns"]), 2)
        self.assertEqual(doc["columns"][1]["name"], "amount_usd")
