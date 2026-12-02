import unittest
from unittest.mock import patch

from app.workflow import CASE_ID, TradeTerms, graph


class TradeCheckTest(unittest.TestCase):
    def test_quantity_is_the_only_discrepancy(self):
        # Stand in for the model response while exercising the actual PDF, booking and graph.
        extracted_terms = TradeTerms(
            trade_reference="DEMO-TRD-0001",
            counterparty="Demo Counterparty Alpha",
            venue="DEMO-VENUE-01",
            instrument_id="DEMO-EQ-001",
            side="BUY",
            quantity=1200,
            quantity_unit="shares",
            unit_price="42.5",
            currency="GBP",
            trade_date="2026-11-24",
            intended_settlement_date="2026-11-26",
        )
        with patch("app.workflow.extract_terms", return_value=extracted_terms) as extractor:
            result = graph.invoke({"case_id": CASE_ID})["result"]

        self.assertIn("1,200 shares", extractor.call_args.args[0])
        self.assertEqual(result["trade_reference"], "DEMO-TRD-0001")
        self.assertEqual(result["booking_version"], 3)
        self.assertEqual(result["outcome"], "discrepancy")
        self.assertEqual(result["discrepancies"], {"quantity": {"confirmed": 1200, "booked": 1000}})
        self.assertEqual(result["source_evidence"], {"page": 1, "text": "Quantity 1,200 shares"})


if __name__ == "__main__":
    unittest.main()
