import mysql.connector
from mysql.connector import Error
import time

# Configuration
DB_CONFIG = {
    'host': '34.130.33.222',
    'user': 'usr',
    'password': 'sofe4630u',
    'database': 'Readings'
}

def fetch_stored_data():
    try:
        # Establish connection to the GKE MySQL Service
        connection = mysql.connector.connect(**DB_CONFIG)
        
        if connection.is_connected():
            cursor = connection.cursor(dictionary=True)
            
            print("--- Checking for new data in MySQL ---")
            # Query the latest 5 records
            query = "SELECT * FROM SmartMeter ORDER BY time DESC LIMIT 5"
            cursor.execute(query)
            
            records = cursor.fetchall()
            if not records:
                print("No data found yet. Waiting for Integration Connector...")
            else:
                for row in records:
                    print(f"ID: {row['ID']} | Loc: {row['profile_name']} | Temp: {row['temperature']:.2f}°C")
            
            cursor.close()
            connection.close()

    except Error as e:
        print(f"Error connecting to MySQL: {e}")

if __name__ == "__main__":
    while True:
        fetch_stored_data()
        print("-" * 40)
        time.sleep(5) # Poll every 5 seconds for the demo
