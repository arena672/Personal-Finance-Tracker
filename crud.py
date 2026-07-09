from db import get_connection

def add_transaction(transaction_type, category, amount, date, description):

    connection = None
    cursor = None

    try:

        connection = get_connection()
        cursor = connection.cursor()

        query = """
        INSERT INTO transactions
        (type, category, amount, date, description)
        VALUES (%s,%s,%s,%s,%s)
        """

        values = (
            transaction_type,
            category,
            amount,
            date,
            description
        )

        cursor.execute(query, values)

        connection.commit()

        print("Transaction added successfully!")

    except Exception as e:

        print("Error:", e)

        if connection:
            connection.rollback()

    finally:

        if cursor:
            cursor.close()

        if connection:
            connection.close()

def get_all_transactions():

    connection = None
    cursor = None

    try:

        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute("SELECT * FROM transactions")

        transactions = cursor.fetchall()

        return transactions

    except Exception as e:

        print("Error:", e)
        return []

    finally:

        if cursor:
            cursor.close()

        if connection:
            connection.close()

def update_transaction(
    transaction_id,
    transaction_type,
    category,
    amount,
    date,
    description
):

    conn = get_connection()

    cursor = conn.cursor()

    query = """
        UPDATE transactions
        SET
            type=%s,
            category=%s,
            amount=%s,
            date=%s,
            description=%s
        WHERE id=%s
    """

    values = (
        transaction_type,
        category,
        amount,
        date,
        description,
        transaction_id
    )

    cursor.execute(query, values)

    conn.commit()

    cursor.close()
    conn.close()

def delete_transaction(transaction_id):

    conn = get_connection()

    cursor = conn.cursor()

    query = """
        DELETE FROM transactions
        WHERE id=%s
    """

    cursor.execute(query, (transaction_id,))

    conn.commit()

    cursor.close()
    conn.close()