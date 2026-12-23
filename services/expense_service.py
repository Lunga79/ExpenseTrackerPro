from database import cursor, conn


def add_expense(user_id, category, amount, date):

    cursor.execute("""
    INSERT INTO expenses(user_id,category,amount,date)
    VALUES(?,?,?,?)
    """, (user_id, category, amount, date))

    conn.commit()


def get_expenses(user_id):

    cursor.execute("""
    SELECT id, category, amount, date
    FROM expenses
    WHERE user_id=?
    ORDER BY date DESC
    """, (user_id,))

    return cursor.fetchall()


def update_expense(expense_id, category, amount, date):

    cursor.execute("""
    UPDATE expenses
    SET category=?, amount=?, date=?
    WHERE id=?
    """, (category, amount, date, expense_id))

    conn.commit()


def delete_expense(expense_id):

    cursor.execute("""
    DELETE FROM expenses
    WHERE id=?
    """, (expense_id,))

    conn.commit()


def total_spent(user_id):

    cursor.execute("""
    SELECT SUM(amount)
    FROM expenses
    WHERE user_id=?
    """, (user_id,))

    total = cursor.fetchone()[0]

    return total if total else 0