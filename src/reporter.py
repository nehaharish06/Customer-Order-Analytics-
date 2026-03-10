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
    df = df.sort_values(by="total_spent", ascending=False)
    summary = {
        "total_customers": len(df),
        "active_customers": int((df['customer_activity_status'] == "ACTIVE_CUSTOMER").sum()),
        "inactive_customers": int((df['customer_activity_status'] == "INACTIVE_CUSTOMER").sum()),
        "platinum_customers": int((df['loyalty_segment'] == "PLATINUM").sum()),
        "gold_customers": int((df['loyalty_segment'] == "GOLD").sum()),
        "silver_customers": int((df['loyalty_segment'] == "SILVER").sum()),
        "bronze_customers": int((df['loyalty_segment'] == "BRONZE").sum()),
        "total_revenue": float(df['total_spent'].sum()),
        "top_customer": df.iloc[0]["customer_name"],
        "top_customer_revenue": float(df.iloc[0]["total_spent"])
    }
    
    with open("analytics_summary.json", "w") as f:
        json.dump(summary, f, indent=4)

    create_visuals(df)


def create_visuals(df):

    fig = plt.figure(figsize=(12,8))

    # Chart 1: Loyalty Distribution
    plt.subplot(2,2,1)
    df['loyalty_segment'].value_counts().plot(kind='bar')
    plt.title("Customer Loyalty Distribution")
    plt.xlabel("Segment")
    plt.ylabel("Customers")

    # Chart 2: Revenue by Loyalty Segment
    plt.subplot(2,2,2)
    df.groupby("loyalty_segment")["total_spent"].sum().plot(kind="bar")
    plt.title("Revenue by Loyalty Segment")
    plt.xlabel("Segment")
    plt.ylabel("Revenue")

    # Chart 3: Top 10 Customers by Revenue
    plt.subplot(2,2,3)
    top_customers = df.sort_values("total_spent", ascending=False).head(10)
    plt.bar(top_customers["customer_name"], top_customers["total_spent"])
    plt.title("Top 10 Customers by Revenue")
    plt.xticks(rotation=45)

    # Chart 4: Active vs Inactive Customers
    plt.subplot(2,2,4)
    df["customer_activity_status"].value_counts().plot(kind="pie", autopct="%1.1f%%")
    plt.title("Customer Activity Status")

    plt.tight_layout()

    plt.savefig("analytics_dashboard.png")