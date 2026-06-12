import requests
import mysql.connector

url = "https://jsonplaceholder.typicode.com/users"

conn = None
cursor = None

try:
    print("Fetching Data From API...")

    response = requests.get(url, timeout=5)
    response.raise_for_status()

    users = response.json()

    print("API Request Successful")

    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="Sindhureddy@3",
        database="api_demo"
    )

    cursor = conn.cursor()

    print("Connected To MySQL")

    query = """
    INSERT INTO users(id,name,username,email)
    VALUES(%s,%s,%s,%s)
    """

    count = 0

    for user in users:

        data = (
            user["id"],
            user["name"],
            user["username"],
            user["email"]
        )

        print("Inserting User:")
        print(user["id"], user["name"])

        cursor.execute(query, data)

        count += 1

    conn.commit()

    print(f"{count} Users Inserted Successfully")

except requests.exceptions.RequestException as e:
    print("API Error:", e)

except mysql.connector.Error as e:
    print("Database Error:", e)

finally:

    if cursor:
        cursor.close()

    if conn:
        conn.close()
        print("Database Connection Closed")