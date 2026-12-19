
import csv
import random
import os
from datetime import date

# Make results reproducible
random.seed(42)

# Project data folder
os.makedirs("data", exist_ok=True)

# Customer information
regions = [
    "Chennai",
    "Coimbatore",
    "Madurai",
    "Trichy",
    "Salem"
]

customer_types = [
    "Residential",
    "Commercial",
    "Industrial"
]

# Base monthly electricity usage
usage_ranges = {
    "Residential": (100, 450),
    "Commercial": (500, 1800),
    "Industrial": (2000, 6000)
}

# Monthly average temperatures
temperatures = [
    26, 28, 31, 34, 36, 35,
    34, 33, 31, 29, 27, 26
]

# Electricity tariff (synthetic sample rates)
tariffs = {
    "Residential": 5.0,
    "Commercial": 8.0,
    "Industrial": 7.0
}

filename = os.path.join(
    "data", "electricity_data.csv"
)

with open(filename, "w", newline="") as file:

    writer = csv.writer(file)

    writer.writerow([
        "date",
        "customer_id",
        "region",
        "customer_type",
        "units_kwh",
        "tariff_rate",
        "bill_amount",
        "temperature_c",
        "is_anomaly"
    ])

    for customer in range(1, 501):

        customer_id = f"CUST{customer:04d}"

        region = random.choice(regions)
        customer_type = random.choice(customer_types)

        min_usage, max_usage = usage_ranges[
            customer_type
        ]

        for month in range(1, 13):

            year = 2026

            # Seasonal electricity variation
            seasonal_factor = (
                1 + (temperatures[month - 1] - 25) * 0.025
            )

            usage = random.uniform(
                min_usage, max_usage
            ) * seasonal_factor

            # Small random monthly variation
            usage *= random.uniform(0.85, 1.15)

            # Insert occasional unusual readings
            anomaly = random.random() < 0.02

            if anomaly:
                usage *= random.uniform(1.8, 2.5)

            usage = round(usage, 2)

            tariff = tariffs[customer_type]

            bill = round(usage * tariff, 2)

            temperature = round(
                temperatures[month - 1]
                + random.uniform(-2, 2), 1
            )

            record_date = date(year, month, 1)

            writer.writerow([
                record_date,
                customer_id,
                region,
                customer_type,
                usage,
                tariff,
                bill,
                temperature,
                anomaly
            ])

print("================================")
print("VoltVision AI Dataset Generated!")
print("================================")
print("Total customers: 500")
print("Total records: 6000")
print("Dataset saved at:", filename)
