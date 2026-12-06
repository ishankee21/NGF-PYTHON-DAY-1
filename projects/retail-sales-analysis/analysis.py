from pathlib import Path
import pandas as pd

DATA_FILE = Path(__file__).with_name("sales_data.csv")
OUTPUT_FILE = Path(__file__).with_name("monthly_revenue.csv")


def main():
    df = pd.read_csv(DATA_FILE)
    df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")
    df["revenue"] = df["quantity"] * df["unit_price"]
    df = df.dropna(subset=["order_date", "category", "region"])

    total_revenue = df["revenue"].sum()
    total_orders = df["order_id"].nunique()
    average_order_value = total_revenue / total_orders if total_orders else 0

    print("\nRETAIL SALES SUMMARY")
    print(f"Total revenue: ₹{total_revenue:,.2f}")
    print(f"Total orders: {total_orders}")
    print(f"Average order value: ₹{average_order_value:,.2f}")

    print("\nRevenue by category:")
    print(df.groupby("category")["revenue"].sum().sort_values(ascending=False).to_string())

    print("\nRevenue by region:")
    print(df.groupby("region")["revenue"].sum().sort_values(ascending=False).to_string())

    monthly = (
        df.assign(month=df["order_date"].dt.to_period("M").astype(str))
        .groupby("month", as_index=False)["revenue"]
        .sum()
        .sort_values("month")
    )
    monthly.to_csv(OUTPUT_FILE, index=False)
    print(f"\nMonthly revenue saved to: {OUTPUT_FILE.name}")


if __name__ == "__main__":
    main()
