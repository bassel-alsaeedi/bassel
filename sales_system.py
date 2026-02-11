from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from typing import Dict, List, Literal

PaymentMethod = Literal["bank", "cash"]


@dataclass
class Customer:
    id: int
    name: str
    phone: str = ""


@dataclass
class InvoiceItem:
    description: str
    quantity: float
    unit_price: float

    @property
    def total(self) -> float:
        return self.quantity * self.unit_price


@dataclass
class SalesInvoice:
    id: int
    customer_id: int
    items: List[InvoiceItem] = field(default_factory=list)
    created_at: datetime = field(default_factory=datetime.now)

    @property
    def total(self) -> float:
        return sum(item.total for item in self.items)


class SalesSystem:
    """نظام مبيعات بسيط جدا: عملاء + فواتير + بنك + صندوق."""

    def __init__(self) -> None:
        self._next_customer_id = 1
        self._next_invoice_id = 1
        self.customers: Dict[int, Customer] = {}
        self.invoices: Dict[int, SalesInvoice] = {}
        self.bank_balance = 0.0
        self.cash_balance = 0.0

    def add_customer(self, name: str, phone: str = "") -> Customer:
        customer = Customer(id=self._next_customer_id, name=name, phone=phone)
        self.customers[customer.id] = customer
        self._next_customer_id += 1
        return customer

    def create_invoice(
        self,
        customer_id: int,
        items: List[InvoiceItem],
        payment_method: PaymentMethod,
    ) -> SalesInvoice:
        if customer_id not in self.customers:
            raise ValueError("العميل غير موجود")
        if not items:
            raise ValueError("الفاتورة يجب أن تحتوي على صنف واحد على الأقل")

        invoice = SalesInvoice(id=self._next_invoice_id, customer_id=customer_id, items=items)
        self.invoices[invoice.id] = invoice
        self._next_invoice_id += 1

        if payment_method == "bank":
            self.bank_balance += invoice.total
        elif payment_method == "cash":
            self.cash_balance += invoice.total
        else:
            raise ValueError("طريقة دفع غير مدعومة")

        return invoice

    def summary(self) -> dict:
        return {
            "customers_count": len(self.customers),
            "invoices_count": len(self.invoices),
            "bank_balance": round(self.bank_balance, 2),
            "cash_balance": round(self.cash_balance, 2),
            "total_sales": round(self.bank_balance + self.cash_balance, 2),
        }


def _print_summary(system: SalesSystem) -> None:
    s = system.summary()
    print("\n--- ملخص النظام ---")
    print(f"عدد العملاء: {s['customers_count']}")
    print(f"عدد الفواتير: {s['invoices_count']}")
    print(f"رصيد البنك: {s['bank_balance']}")
    print(f"رصيد الصندوق: {s['cash_balance']}")
    print(f"إجمالي المبيعات: {s['total_sales']}")


def run_demo_cli() -> None:
    system = SalesSystem()

    while True:
        print("\nاختر عملية:")
        print("1) إضافة عميل")
        print("2) إنشاء فاتورة مبيعات")
        print("3) عرض الملخص")
        print("4) خروج")
        choice = input("رقم العملية: ").strip()

        if choice == "1":
            name = input("اسم العميل: ").strip()
            phone = input("رقم الهاتف (اختياري): ").strip()
            customer = system.add_customer(name=name, phone=phone)
            print(f"تمت إضافة العميل برقم: {customer.id}")

        elif choice == "2":
            try:
                customer_id = int(input("رقم العميل: ").strip())
                description = input("اسم الصنف: ").strip()
                quantity = float(input("الكمية: ").strip())
                unit_price = float(input("سعر الوحدة: ").strip())
                payment_method = input("طريقة الدفع (bank/cash): ").strip()
                invoice = system.create_invoice(
                    customer_id=customer_id,
                    items=[InvoiceItem(description=description, quantity=quantity, unit_price=unit_price)],
                    payment_method=payment_method,  # type: ignore[arg-type]
                )
                print(f"تم إنشاء فاتورة رقم {invoice.id} بإجمالي {invoice.total}")
            except ValueError as e:
                print(f"خطأ: {e}")

        elif choice == "3":
            _print_summary(system)

        elif choice == "4":
            print("تم الإغلاق.")
            return

        else:
            print("اختيار غير صحيح.")


if __name__ == "__main__":
    run_demo_cli()
