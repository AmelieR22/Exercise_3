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