import mysql.connector
import pandas as pd

def connect_mysql():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="8333080717@Vnr",
        database="connecting_python"
    )

def load_data_into_mysql(df):
    conn = connect_mysql()
    cursor = conn.cursor()

    create_table_query = """
    CREATE TABLE IF NOT EXISTS load_data_mysql (
        id INT AUTO_INCREMENT PRIMARY KEY,
        customer_id INT NOT NULL,
        first_name VARCHAR(255),
        last_name VARCHAR(255),
        address VARCHAR(255),
        email VARCHAR(255),
        registration_date DATE,
        loyalty_status VARCHAR(50)
    );
    """
    print(create_table_query)   # Debug: show SQL
    cursor.execute(create_table_query)
    conn.commit()

    insert_query = """
        INSERT INTO load_data_mysql
        (customer_id, first_name, last_name, email, address, registration_date, loyalty_status)
        VALUES (%s, %s, %s, %s, %s, %s, %s)
    """

    for _, row in df.iterrows():
        data = (
            row["customer_id"],
            row["first_name"],
            row["last_name"],
            row.get("email"),
            row.get("address"),
            row.get("registration_date"),
            row.get("loyalty_status"),
        )
        cursor.execute(insert_query, data)

    conn.commit()
    conn.close()
    print("Table created and data inserted successfully!")
