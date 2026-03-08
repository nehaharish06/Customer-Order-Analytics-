import json
import matplotlib.pyplot as plt

def generate_reports(df):

    # Save CSV report
    report_cols = [
        'customer_id',
        'customer_name',
        'total_orders',
        'total_spent',
        'average_order_value',
        'loyalty_segment',
        'customer_activity_status'
    ]

    df[report_cols].to_csv("customer_loyalty_report.csv", index=False)

    summary = {
        "total_customers": len(df),
        "active_customers": int((df['customer_activity_status'] == "ACTIVE_CUSTOMER").sum()),
        "inactive_customers": int((df['customer_activity_status'] == "INACTIVE_CUSTOMER").sum()),
        "platinum_customers": int((df['loyalty_segment'] == "PLATINUM").sum()),
        "gold_customers": int((df['loyalty_segment'] == "GOLD").sum()),
        "silver_customers": int((df['loyalty_segment'] == "SILVER").sum()),
        "bronze_customers": int((df['loyalty_segment'] == "BRONZE").sum()),
        "total_revenue": float(df['total_spent'].sum())
    }

    with open("analytics_summary.json", "w") as f:
        json.dump(summary, f, indent=4)

    create_visuals(df)


def create_visuals(df):

    loyalty_counts = df['loyalty_segment'].value_counts()

    plt.figure()
    loyalty_counts.plot(kind='bar')
    plt.title("Customer Loyalty Distribution")
    plt.ylabel("Number of Customers")
    plt.xlabel("Segment")

    plt.savefig("loyalty_distribution.png")