#!/usr/bin/env python3
"""
TEST_CASES.py
Unit tests for process_data.py
Step 3: Tests written to replicate the bug before fixing it.
Step 4: Tests that confirm the fix works correctly.
"""

import unittest
import os
import json
import csv
import tempfile
import shutil
import sys

CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
if CURRENT_DIR not in sys.path:
    sys.path.insert(0, CURRENT_DIR)

from process_data import DataProcessor


class TestExportCustomerDataBug(unittest.TestCase):
    """
    Tests targeting the bug identified in error.log:
        ERROR - Error exporting data: 'dict' object has no attribute 'keys'

    Root cause: export_customer_data() calls
        next(iter(self.customers.values())).keys()
    If self.customers is empty (load_data() was never called or failed),
    next() raises StopIteration which is caught and logged as the dict error.
    Additionally, the fieldnames derivation is fragile and doesn't match
    the actual keys present after process_transactions() enriches the data.
    """

    def setUp(self):
        """Set up a temp directory and sample data files for each test."""
        self.test_dir = tempfile.mkdtemp()

        # Write a small customers CSV
        self.customers_file = os.path.join(self.test_dir, "customers.csv")
        with open(self.customers_file, "w", newline="") as f:
            writer = csv.DictWriter(
                f, fieldnames=["customer_id", "name", "email", "join_date"]
            )
            writer.writeheader()
            writer.writerows([
                {"customer_id": "C001", "name": "Alice", "email": "alice@example.com", "join_date": "2023-01-01"},
                {"customer_id": "C002", "name": "Bob",   "email": "bob@example.com",   "join_date": "2023-02-01"},
            ])

        # Write a small transactions CSV
        self.transactions_file = os.path.join(self.test_dir, "transactions.csv")
        with open(self.transactions_file, "w", newline="") as f:
            writer = csv.DictWriter(
                f, fieldnames=["transaction_id", "customer_id", "amount", "date", "category"]
            )
            writer.writeheader()
            writer.writerows([
                {"transaction_id": "T001", "customer_id": "C001", "amount": "100.00", "date": "2024-01-01", "category": "electronics"},
                {"transaction_id": "T002", "customer_id": "C002", "amount": "50.00",  "date": "2024-01-02", "category": "clothing"},
            ])

        self.output_csv  = os.path.join(self.test_dir, "output.csv")
        self.output_json = os.path.join(self.test_dir, "output.json")

    def tearDown(self):
        shutil.rmtree(self.test_dir)

    # ------------------------------------------------------------------
    # BUG-REPLICATION TEST (Step 3)
    # This test fails on the original code because self.customers is empty
    # when load_data() is never called before export_customer_data().
    # ------------------------------------------------------------------
    def test_export_csv_fails_when_customers_empty(self):
        """
        Replicates the bug: calling export_customer_data() without first
        loading data should not crash with an unhandled exception — it
        should return False and log an error gracefully.

        On the ORIGINAL code this silently returns False due to
        StopIteration being swallowed, but the CSV file is not written,
        which is the symptom reported in the error log.
        """
        processor = DataProcessor(self.customers_file)
        # Deliberately skip load_data() — customers dict is empty
        result = processor.export_customer_data(self.output_csv, "csv")
        # Should return False (not crash), and should NOT create a file
        self.assertFalse(result, "export should return False when no customer data is loaded")
        self.assertFalse(os.path.exists(self.output_csv), "no CSV should be written when customers is empty")

    # ------------------------------------------------------------------
    # FIXED-BEHAVIOUR TESTS (Step 4)
    # These tests confirm the fix works end-to-end.
    # ------------------------------------------------------------------
    def test_export_csv_succeeds_after_load(self):
        """After load_data(), CSV export should succeed and contain correct rows."""
        processor = DataProcessor(self.customers_file)
        self.assertTrue(processor.load_data())
        result = processor.export_customer_data(self.output_csv, "csv")
        self.assertTrue(result, "export_customer_data should return True on success")
        self.assertTrue(os.path.exists(self.output_csv), "output CSV file should exist")

        with open(self.output_csv, newline="") as f:
            rows = list(csv.DictReader(f))
        self.assertEqual(len(rows), 2)
        customer_ids = {r["customer_id"] for r in rows}
        self.assertIn("C001", customer_ids)
        self.assertIn("C002", customer_ids)

    def test_export_csv_includes_transaction_totals(self):
        """
        After load + process_transactions, CSV export must include
        the enriched fields (total_spent, transaction_count).
        """
        processor = DataProcessor(self.customers_file)
        processor.load_data()
        processor.process_transactions(self.transactions_file)
        result = processor.export_customer_data(self.output_csv, "csv")
        self.assertTrue(result)

        with open(self.output_csv, newline="") as f:
            rows = list(csv.DictReader(f))

        alice = next(r for r in rows if r["customer_id"] == "C001")
        self.assertIn("total_spent", alice)
        self.assertAlmostEqual(float(alice["total_spent"]), 100.0)
        self.assertEqual(int(alice["transaction_count"]), 1)

    def test_export_json_succeeds(self):
        """JSON export should produce valid JSON containing all customers."""
        processor = DataProcessor(self.customers_file)
        processor.load_data()
        result = processor.export_customer_data(self.output_json, "json")
        self.assertTrue(result)

        with open(self.output_json) as f:
            data = json.load(f)
        self.assertIn("C001", data)
        self.assertIn("C002", data)

    def test_export_unsupported_format_returns_false(self):
        """Unsupported format string should return False without crashing."""
        processor = DataProcessor(self.customers_file)
        processor.load_data()
        result = processor.export_customer_data(self.output_csv, "xml")
        self.assertFalse(result)


class TestLoadData(unittest.TestCase):
    """Basic sanity tests for load_data()."""

    def setUp(self):
        self.test_dir = tempfile.mkdtemp()
        self.customers_file = os.path.join(self.test_dir, "customers.csv")
        with open(self.customers_file, "w", newline="") as f:
            writer = csv.DictWriter(
                f, fieldnames=["customer_id", "name", "email", "join_date"]
            )
            writer.writeheader()
            writer.writerow({"customer_id": "C001", "name": "Alice", "email": "a@b.com", "join_date": "2023-01-01"})

    def tearDown(self):
        shutil.rmtree(self.test_dir)

    def test_load_data_returns_true_on_success(self):
        processor = DataProcessor(self.customers_file)
        self.assertTrue(processor.load_data())
        self.assertIn("C001", processor.customers)

    def test_load_data_returns_false_on_missing_file(self):
        processor = DataProcessor("/nonexistent/path/customers.csv")
        self.assertFalse(processor.load_data())


class TestCalculateCustomerMetrics(unittest.TestCase):
    """Tests for the metrics calculation."""

    def setUp(self):
        self.test_dir = tempfile.mkdtemp()
        self.customers_file = os.path.join(self.test_dir, "customers.csv")
        self.transactions_file = os.path.join(self.test_dir, "transactions.csv")

        with open(self.customers_file, "w", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=["customer_id", "name", "email", "join_date"])
            writer.writeheader()
            for i in range(1, 4):
                writer.writerow({"customer_id": f"C00{i}", "name": f"User{i}", "email": f"u{i}@x.com", "join_date": "2023-01-01"})

        with open(self.transactions_file, "w", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=["transaction_id", "customer_id", "amount", "date", "category"])
            writer.writeheader()
            writer.writerows([
                {"transaction_id": "T1", "customer_id": "C001", "amount": "100", "date": "2024-01-01", "category": "A"},
                {"transaction_id": "T2", "customer_id": "C002", "amount": "200", "date": "2024-01-02", "category": "B"},
            ])

    def tearDown(self):
        shutil.rmtree(self.test_dir)

    def test_metrics_total_revenue(self):
        processor = DataProcessor(self.customers_file)
        processor.load_data()
        processor.process_transactions(self.transactions_file)
        metrics = processor.calculate_customer_metrics()
        self.assertAlmostEqual(metrics["total_revenue"], 300.0)

    def test_metrics_average_transaction_value(self):
        processor = DataProcessor(self.customers_file)
        processor.load_data()
        processor.process_transactions(self.transactions_file)
        metrics = processor.calculate_customer_metrics()
        self.assertAlmostEqual(metrics["average_transaction_value"], 150.0)

    def test_metrics_empty_customers(self):
        processor = DataProcessor(self.customers_file)
        # Don't load data
        metrics = processor.calculate_customer_metrics()
        self.assertEqual(metrics, {})


if __name__ == "__main__":
    unittest.main(verbosity=2)
