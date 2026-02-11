import unittest

from sales_system import InvoiceItem, SalesSystem


class SalesSystemTests(unittest.TestCase):
    def test_add_customer_and_create_cash_invoice(self):
        system = SalesSystem()
        customer = system.add_customer("Ali", "0500000000")
        invoice = system.create_invoice(
            customer_id=customer.id,
            items=[InvoiceItem(description="Laptop", quantity=2, unit_price=1500)],
            payment_method="cash",
        )

        self.assertEqual(invoice.total, 3000)
        self.assertEqual(system.cash_balance, 3000)
        self.assertEqual(system.bank_balance, 0)

    def test_create_bank_invoice(self):
        system = SalesSystem()
        customer = system.add_customer("Sara")
        system.create_invoice(
            customer_id=customer.id,
            items=[InvoiceItem(description="Mouse", quantity=3, unit_price=50)],
            payment_method="bank",
        )

        summary = system.summary()
        self.assertEqual(summary["bank_balance"], 150)
        self.assertEqual(summary["cash_balance"], 0)
        self.assertEqual(summary["invoices_count"], 1)


if __name__ == "__main__":
    unittest.main()
