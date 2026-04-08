#Adapter
import json


# Legacy reporting system (can't modify - external library)
class LegacyReportGenerator:
    def generate_report(self, data: dict) -> str:
        """Returns XML format - old system"""
        xml = "<report>\n"
        for key, value in data.items():
            xml += f"  <{key}>{value}</{key}>\n"
        xml += "</report>"
        return xml


# New analytics dashboard expects JSON
class AnalyticsDashboard:
    def display(self, json_data: str):
        data = json.loads(json_data)
        print("=== Analytics Dashboard ===")
        for key, value in data.items():
            print(f"  {key}: {value}")


# Current ugly solution - conversion logic scattered everywhere
def show_sales_report():
    legacy = LegacyReportGenerator()
    dashboard = AnalyticsDashboard()

    report_data = {"total_sales": 150000, "orders": 1234, "avg_order": 121.55}

    # XML from legacy system
    xml_report = legacy.generate_report(report_data)

    # Manual conversion everywhere this is needed
    json_report = json.dumps(report_data)  # Cheating - we still have original data here

    dashboard.display(json_report)


def show_inventory_report():
    legacy = LegacyReportGenerator()
    dashboard = AnalyticsDashboard()

    report_data = {"total_items": 5000, "low_stock": 45, "out_of_stock": 12}

    # Same conversion repeated
    xml_report = legacy.generate_report(report_data)
    json_report = json.dumps(report_data)

    dashboard.display(json_report)


# Usage
if __name__ == "__main__":
    show_sales_report()
    show_inventory_report()

    #Decorator
    class Order:
    def __init__(self, base_price: float):
        self.base_price = base_price

    def calculate_total(
        self,
        has_express_shipping: bool = False,
        has_insurance: bool = False,
        has_gift_wrap: bool = False,
        discount_percent: float = 0,
        is_premium_member: bool = False
    ) -> float:
        """Calculate order total - all options handled with flags"""

        total = self.base_price
        breakdown = [f"Base price: {self.base_price}€"]

        # Express shipping
        if has_express_shipping:
            shipping_cost = 15.00
            total += shipping_cost
            breakdown.append(f"Express shipping: +{shipping_cost}€")

        # Insurance
        if has_insurance:
            insurance_cost = self.base_price * 0.05
            total += insurance_cost
            breakdown.append(f"Insurance (5%): +{insurance_cost}€")

        # Gift wrap
        if has_gift_wrap:
            wrap_cost = 5.00
            total += wrap_cost
            breakdown.append(f"Gift wrap: +{wrap_cost}€")

        # Discount
        if discount_percent > 0:
            discount = total * (discount_percent / 100)
            total -= discount
            breakdown.append(f"Discount ({discount_percent}%): -{discount}€")

        # Premium member discount
        if is_premium_member:
            premium_discount = total * 0.10
            total -= premium_discount
            breakdown.append(f"Premium member (10%): -{premium_discount}€")

        for line in breakdown:
            print(line)
        print(f"TOTAL: {total}€")

        return total


# Usage - boolean flags everywhere
if __name__ == "__main__":
    order = Order(100.00)

    # Simple order
    order.calculate_total()

    print("\n---\n")

    # Complex order - unreadable
    order.calculate_total(
        has_express_shipping=True,
        has_insurance=True,
        has_gift_wrap=True,
        discount_percent=15,
        is_premium_member=True
    )