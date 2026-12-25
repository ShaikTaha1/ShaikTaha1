import unittest
from gdpr_eraser.eraser import erase_subject

class TestGdprEraser(unittest.TestCase):
    def test_cascades_erasure_and_returns_receipt(self) -> None:
        tables = {
            "bronze_orders": [{"customer_id": "C1"}, {"customer_id": "C2"}],
            "silver_orders": [{"customer_id": "C1"}],
            "dim_customer": [{"customer_id": "C1"}, {"customer_id": "C2"}],
        }
        res = erase_subject(tables, "C1")
        self.assertEqual(res["total_erased"], 3)
        self.assertEqual(len(res["tables"]["bronze_orders"]), 1)
        self.assertEqual(len(res["subject_token"]), 16)
