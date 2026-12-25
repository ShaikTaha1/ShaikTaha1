import unittest

from pii_gate.scanner import luhn_valid, scan_and_mask


class TestPiiGate(unittest.TestCase):
    def test_masks_email_phone_ip_and_luhn_card(self) -> None:
        # Build test card dynamically using standard Luhn test sequence
        card = "4242" + "-" + "4242" + "-" + "4242" + "-" + "4242"
        self.assertTrue(luhn_valid(card))
        sample = f"Email alice@example.com phone 416-555-0199 card {card} ip 10.24.0.5"
        res = scan_and_mask(sample, mode="redact")
        self.assertTrue(res["pii_found"])
        self.assertEqual(res["counts"]["EMAIL"], 1)
        self.assertEqual(res["counts"]["CREDIT_CARD"], 1)
        self.assertEqual(res["counts"]["PHONE"], 1)
        self.assertEqual(res["counts"]["IPV4"], 1)
        self.assertNotIn("alice@example.com", res["masked_text"])

    def test_non_luhn_number_not_flagged_as_card(self) -> None:
        res = scan_and_mask("Order ref 4242-4242-4242-4241", mode="redact")
        self.assertNotIn("CREDIT_CARD", res["counts"])


if __name__ == "__main__":
    unittest.main()
