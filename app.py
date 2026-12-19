from pdf_report import generate_pdf_report
from insights import generate_insights
import streamlit as st
import pandas as pd
import plotly.express as px
import os

from prediction import predict_consumption
from anomaly import detect_anomalies

# -----------------------------
# PAGE CONFIGURATION
# -----------------------------

st.set_page_config(
    page_title="VoltVision AI",
    page_icon="⚡",
    layout="wide"
)

# -----------------------------
# CUSTOM CSS
# -----------------------------

st.markdown("""
<style>

.stApp {
    background-color: #0B1120;
    color: #FFFFFF;
}

section[data-testid="stSidebar"] {
    background-color: #111C30;
}

h1, h2, h3 {
    color: #FFFFFF !important;
}

div[data-testid="stMetric"] {
    background-color: #17243A;
    padding: 18px;
    border-radius: 12px;
    border: 1px solid #263B59;
}

div.stButton > button {
    background-color: #1677FF;
    color: white;
    border-radius: 8px;
    border: none;
    padding: 10px 20px;
}

div.stButton > button:hover {
    background-color: #005CE6;
    color: white;
}

</style>
""", unsafe_allow_html=True)


# -----------------------------
# LOAD AND UPLOAD DATASET
# -----------------------------

BASE_DIR = os.path.dirname(
    os.path.abspath(__file__)
)

DATA_PATH = os.path.join(
    BASE_DIR,
    "data",
    "electricity_data.csv"
)

st.sidebar.divider()

st.sidebar.subheader("📁 Data Management")

uploaded_file = st.sidebar.file_uploader(
    "Upload Electricity CSV",
    type=["csv"]
)

required_columns = [
    "date",
    "customer_id",
    "region",
    "customer_type",
    "units_kwh",
    "tariff_rate",
    "bill_amount",
    "temperature_c"
]

if uploaded_file is not None:

    try:
        uploaded_df = pd.read_csv(uploaded_file)

        missing_columns = [
            col for col in required_columns
            if col not in uploaded_df.columns
        ]

        if missing_columns:
            st.sidebar.error(
                "Missing columns: "
                + ", ".join(missing_columns)
            )

            df = pd.read_csv(DATA_PATH)

        else:
            uploaded_df["date"] = pd.to_datetime(
                uploaded_df["date"],
                errors="raise"
            )

            numeric_columns = [
                "units_kwh",
                "tariff_rate",
                "bill_amount",
                "temperature_c"
            ]

            for col in numeric_columns:
                uploaded_df[col] = pd.to_numeric(
                    uploaded_df[col],
                    errors="raise"
                )

            if uploaded_df.empty:
                raise ValueError("CSV contains no records.")

            if uploaded_df[required_columns].isnull().any().any():
                raise ValueError(
                    "Required columns contain missing values."
                )

            if (
                uploaded_df["units_kwh"] < 0
            ).any():
                raise ValueError(
                    "Electricity usage cannot be negative."
                )

            df = uploaded_df

            st.sidebar.success(
                "Custom dataset loaded!"
            )

    except Exception as e:

        st.sidebar.error(
            f"Invalid CSV: {e}"
        )

        df = pd.read_csv(DATA_PATH)
        df["date"] = pd.to_datetime(df["date"])

else:

    df = pd.read_csv(DATA_PATH)

    df["date"] = pd.to_datetime(df["date"])

    st.sidebar.info(
        "Using default electricity dataset."
    )


# -----------------------------
# SIDEBAR
# -----------------------------

st.sidebar.title("⚡ VOLTVISION AI")
st.caption(
    f"Currently analyzing {len(df):,} electricity records"
)

st.sidebar.caption(
    "SMART ENERGY INTELLIGENCE"
)

page = st.sidebar.radio(
    "MAIN MENU",
    [
        "Overview",
        "Analytics",
        "AI Prediction",
        "Anomaly Detection",
        "AI Business Insights",
        "Reports"
    ]
)

st.sidebar.divider()

st.sidebar.info(
    "AI-powered electricity analytics platform"
)

# -----------------------------
# COMMON METRICS
# -----------------------------

total_units = df["units_kwh"].sum()

total_revenue = df["bill_amount"].sum()

total_customers = df["customer_id"].nunique()

average_usage = df["units_kwh"].mean()

# -----------------------------
# OVERVIEW PAGE
# -----------------------------

if page == "Overview":

    st.title("⚡ VoltVision AI")

    st.subheader(
        "Smart Electricity Analytics Platform"
    )

    st.write(
        "Transform electricity data into "
        "intelligent business decisions using "
        "Data Analytics and Machine Learning."
    )

    st.divider()

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "Total Consumption",
        f"{total_units:,.0f} kWh"
    )

    c2.metric(
        "Total Revenue",
        f"₹{total_revenue:,.0f}"
    )

    c3.metric(
        "Total Customers",
        total_customers
    )

    c4.metric(
        "Average Usage",
        f"{average_usage:,.1f} kWh"
    )

    st.divider()

    st.subheader("About Our Company")

    st.write(
        "VoltVision Energy Solutions is a "
        "technology-driven electricity analytics "
        "platform designed to help energy "
        "companies understand consumption, "
        "predict demand and identify unusual "
        "usage patterns."
    )

    st.subheader("Our Services")

    a, b, c = st.columns(3)

    a.info(
        "📊 Data Analytics\n\n"
        "Interactive electricity usage reports."
    )

    b.info(
        "🤖 AI Prediction\n\n"
        "Machine learning-based consumption forecasts."
    )

    c.info(
        "🚨 Anomaly Detection\n\n"
        "Identify unusual electricity consumption."
    )

# -----------------------------
# ANALYTICS PAGE
# -----------------------------

elif page == "Analytics":

    st.title("📊 Electricity Analytics")

    region = st.selectbox(
        "Select Region",
        ["All"] + sorted(df["region"].unique())
    )

    category = st.selectbox(
        "Customer Category",
        ["All"] + sorted(df["customer_type"].unique())
    )

    filtered = df.copy()

    if region != "All":
        filtered = filtered[
            filtered["region"] == region
        ]

    if category != "All":
        filtered = filtered[
            filtered["customer_type"] == category
        ]

    c1, c2, c3 = st.columns(3)

    c1.metric(
        "Consumption",
        f"{filtered['units_kwh'].sum():,.0f} kWh"
    )

    c2.metric(
        "Revenue",
        f"₹{filtered['bill_amount'].sum():,.0f}"
    )

    c3.metric(
        "Customers",
        filtered["customer_id"].nunique()
    )

    st.divider()

    monthly = (
        filtered.groupby("date")["units_kwh"]
        .sum()
        .reset_index()
    )

    fig = px.line(
        monthly,
        x="date",
        y="units_kwh",
        markers=True,
        title="Monthly Electricity Consumption"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    region_data = (
        filtered.groupby("region")["units_kwh"]
        .sum()
        .reset_index()
    )

    fig2 = px.bar(
        region_data,
        x="region",
        y="units_kwh",
        color="region",
        title="Regional Consumption"
    )

    st.plotly_chart(
        fig2,
        use_container_width=True
    )

    st.subheader("Customer Category Analysis")

    category_data = (
        filtered.groupby("customer_type")["units_kwh"]
        .sum()
        .reset_index()
    )

    fig3 = px.pie(
        category_data,
        names="customer_type",
        values="units_kwh"
    )

    st.plotly_chart(
        fig3,
        use_container_width=True
    )

# -----------------------------
# AI PREDICTION PAGE
# -----------------------------

elif page == "AI Prediction":

    st.title("🤖 AI Consumption Prediction")

    st.write(
        "Predict future electricity consumption "
        "using a Linear Regression model."
    )

    if st.button("Generate AI Prediction"):

        predictions = predict_consumption(df)

        prediction_df = pd.DataFrame({
            "Month": [
                "Future Month 1",
                "Future Month 2",
                "Future Month 3"
            ],
            "Predicted Consumption (kWh)": (
                predictions.round(2)
            )
        })

        st.subheader("Prediction Results")

        st.dataframe(
            prediction_df,
            use_container_width=True
        )

        fig = px.bar(
            prediction_df,
            x="Month",
            y="Predicted Consumption (kWh)",
            title="Future Electricity Demand"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

        st.success(
            "Electricity prediction completed!"
        )

# -----------------------------
# ANOMALY DETECTION PAGE
# -----------------------------

elif page == "Anomaly Detection":

    st.title("🚨 AI Anomaly Detection")

    st.write(
        "Identify unusual electricity consumption "
        "patterns using Isolation Forest."
    )

    if st.button("Run Anomaly Detection"):

        results = detect_anomalies(df)

        unusual = results[
            results["AI_Anomaly"] == True
        ]

        normal = results[
            results["AI_Anomaly"] == False
        ]

        c1, c2 = st.columns(2)

        c1.metric(
            "Unusual Records",
            len(unusual)
        )

        c2.metric(
            "Normal Records",
            len(normal)
        )

        st.subheader("Unusual Consumption Records")

        st.dataframe(
            unusual,
            use_container_width=True
        )

        st.download_button(
            "Download Anomaly Report",
            results.to_csv(index=False),
            "voltvision_anomaly_report.csv",
            "text/csv"
        )

        st.success(
            "Anomaly analysis completed!"
        )

# -----------------------------
# REPORTS PAGE
# -----------------------------

elif page == "Reports":
    st.divider()

    st.subheader("📄 Download Business Report")

    st.write(
        "Generate a professional PDF report "
        "containing your latest electricity analytics."
    )

    if st.button("Generate PDF Report"):

        insights = generate_insights(df)

        pdf_data = generate_pdf_report(df, insights)

        st.download_button(
            label="⬇️ Download VoltVision AI Report",
            data=pdf_data,
            file_name="VoltVision_AI_Business_Report.pdf",
            mime="application/pdf"
        )

        st.success("PDF report generated successfully!")

        st.title("📁 Analytics Reports")

        st.write(
            "Download electricity analytics data "
            "and machine learning reports."
        )

        st.subheader("Dataset Report")

        st.dataframe(
            df.head(20),
            use_container_width=True
        )

        st.download_button(
            "Download Electricity Dataset",
            df.to_csv(index=False),
            "voltvision_electricity_data.csv",
            "text/csv"
        )

    st.divider()

    st.subheader("Business Summary")

    st.write(
        f"Total customers: {total_customers}"
    )

    st.write(
        f"Total consumption: {total_units:,.2f} kWh"
    )

    st.write(
        f"Total revenue: ₹{total_revenue:,.2f}"
    )

    st.write(
        f"Average usage: {average_usage:,.2f} kWh"
    )

    st.success(
        "VoltVision AI reporting system is ready!"
    )


# -----------------------------
# AI BUSINESS INSIGHTS PAGE
# -----------------------------

elif page == "AI Business Insights":

    st.title("🧠 AI Business Insights")

    st.write(
        "Automatically analyze electricity "
        "data and generate business intelligence."
    )

    st.divider()

    if st.button("Generate Business Insights"):

        insights = generate_insights(df)

        st.subheader("AI Generated Insights")

        for i, insight in enumerate(insights, 1):

            st.info(
                f"Insight {i}\n\n{insight}"
            )

        st.success(
            "Business analysis completed successfully!"
        )


# -----------------------------
# FOOTER
# -----------------------------

st.divider()

st.caption(
    "© 2026 VoltVision Energy Solutions | "
    "Powered by Python, Data Analytics and AI"
)
