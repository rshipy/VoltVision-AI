
import pandas as pd
from sklearn.linear_model import LinearRegression

def predict_consumption(df):

    # Prepare monthly data
    monthly = (
        df.groupby("date")["units_kwh"]
        .sum()
        .reset_index()
    )

    monthly["date"] = pd.to_datetime(monthly["date"])

    monthly["month_number"] = range(len(monthly))

    X = monthly[["month_number"]]
    y = monthly["units_kwh"]

    # Train machine learning model
    model = LinearRegression()
    model.fit(X, y)

    # Predict next 3 months
    future_months = pd.DataFrame({
        "month_number": range(
            len(monthly), len(monthly) + 3
        )
    })

    predictions = model.predict(future_months)

    return predictions
