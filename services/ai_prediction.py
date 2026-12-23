import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
from database import cursor


def predict_spending(user_id, budget):

    cursor.execute("""
    SELECT amount, date
    FROM expenses
    WHERE user_id=?
    ORDER BY date
    """, (user_id,))

    rows = cursor.fetchall()

    if len(rows) < 2:
        return "Need more expense data for AI prediction"

    df = pd.DataFrame(rows, columns=["amount", "date"])

    df["day"] = np.arange(len(df))

    X = df[["day"]]
    y = df["amount"]

    model = LinearRegression()
    model.fit(X, y)

    prediction = model.predict([[len(df) + 30]])[0]

    prediction = round(float(prediction), 2)

    if prediction > budget:
        return f"⚠ AI Warning: Overspending predicted ({prediction})"

    elif prediction > budget * 0.8:
        return f"⚠ AI Alert: High spending trend ({prediction})"

    return f"✔ AI Prediction: Spending under control ({prediction})"