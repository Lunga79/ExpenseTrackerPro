from database import cursor, conn


def register(username, password, currency, budget):

    try:
        cursor.execute("""
        INSERT INTO users(username,password,currency,budget)
        VALUES(?,?,?,?)
        """, (username, password, currency, budget))

        conn.commit()

        return True

    except:
        return False


def login(username, password):

    cursor.execute("""
    SELECT * FROM users
    WHERE username=? AND password=?
    """, (username, password))

    return cursor.fetchone()