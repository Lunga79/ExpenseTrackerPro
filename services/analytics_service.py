import pandas as pd
from database import cursor


def category_summary(user_id):

    cursor.execute("""
    SELECT category, amount
    FROM expenses
    WHERE user_id=?
    """, (user_id,))

    data = cursor.fetchall()

    if not data:
        return {}

    df = pd.DataFrame(data, columns=["category", "amount"])

    return df.groupby("category")["amount"].sum().to_dict()