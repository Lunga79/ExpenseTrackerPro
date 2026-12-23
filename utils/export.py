import os
import pandas as pd
from database import cursor


def export_excel(user_id):
    cursor.execute("""
    SELECT category, amount, date
    FROM expenses
    WHERE user_id=?
    """, (user_id,))

    data = cursor.fetchall()

    if not data:
        return "No expenses found"

    df = pd.DataFrame(
        data,
        columns=["Category", "Amount", "Date"]
    )

    # Get the path to the current user's Documents folder
    documents_folder = os.path.expanduser("~/Documents")

    # Combine the folder path with your file name
    file_path = os.path.join(documents_folder, "expenses_export.xlsx")

    # Save to the secure documents path
    df.to_excel(file_path, index=False)

    return file_path
