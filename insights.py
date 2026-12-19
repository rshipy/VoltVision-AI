
import pandas as pd


def generate_insights(df):

    insights = []

    # 1. Regional consumption analysis
    region_usage = (
        df.groupby("region")["units_kwh"]
        .sum()
    )

    highest_region = region_usage.idxmax()

    insights.append(
        f"📍 {highest_region} has the highest "
        f"electricity consumption with "
        f"{region_usage.max():,.2f} kWh."
    )

    # 2. Customer category analysis
    category_usage = (
        df.groupby("customer_type")["units_kwh"]
        .sum()
    )

    highest_category = category_usage.idxmax()

    insights.append(
        f"🏢 {highest_category} customers "
        f"contribute the highest electricity "
        f"consumption."
    )

    # 3. Revenue analysis
    category_revenue = (
        df.groupby("customer_type")["bill_amount"]
        .sum()
    )

    highest_revenue = category_revenue.idxmax()

    insights.append(
        f"💰 {highest_revenue} customers "
        f"generate the highest revenue."
    )

    # 4. Monthly consumption analysis
    monthly = (
        df.groupby("date")["units_kwh"]
        .sum()
        .sort_index()
    )

    if len(monthly) >= 2:

        previous = monthly.iloc[-2]
        current = monthly.iloc[-1]

        if previous != 0:

            change = (
                (current - previous) / previous
            ) * 100

            if change > 0:

                insights.append(
                    f"📈 Electricity consumption "
                    f"increased by {change:.2f}% "
                    f"compared with the previous month."
                )

            elif change < 0:

                insights.append(
                    f"📉 Electricity consumption "
                    f"decreased by {abs(change):.2f}% "
                    f"compared with the previous month."
                )

            else:

                insights.append(
                    "Electricity consumption remained stable."
                )

    # 5. Customer usage analysis
    customer_usage = (
        df.groupby("customer_id")["units_kwh"]
        .sum()
    )

    highest_customer = customer_usage.idxmax()

    insights.append(
        f"👤 Customer {highest_customer} "
        f"has the highest total recorded "
        f"electricity usage."
    )

    # 6. Anomaly information
    if "AI_Anomaly" in df.columns:

        anomaly_count = int(
            df["AI_Anomaly"].sum()
        )

        insights.append(
            f"🚨 AI identified {anomaly_count} "
            f"unusual consumption records."
        )

    elif "is_anomaly" in df.columns:

        anomaly_count = int(
            df["is_anomaly"].sum()
        )

        insights.append(
            f"🚨 The dataset contains "
            f"{anomaly_count} records labelled "
            f"as unusual in the sample data."
        )

    # 7. Average consumption
    average_usage = df["units_kwh"].mean()

    insights.append(
        f"📊 Average electricity consumption "
        f"per record is {average_usage:,.2f} kWh."
    )

    return insights
