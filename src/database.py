import sqlite3
import os

# Get the project root directory
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Database folder
DATABASE_FOLDER = os.path.join(BASE_DIR, "database")

# Create the folder if it doesn't exist
os.makedirs(DATABASE_FOLDER, exist_ok=True)

# Full path to the database file
DATABASE = os.path.join(DATABASE_FOLDER, "predictions.db")


# Create database and table
def create_database():

    connection = sqlite3.connect(DATABASE)

    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS predictions (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            news TEXT NOT NULL,

            prediction TEXT NOT NULL,

            confidence REAL NOT NULL,

            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP

        )
    """)

    connection.commit()
    connection.close()

    print("✅ Database Ready")


# Save prediction
def save_prediction(news, prediction, confidence):

    connection = sqlite3.connect(DATABASE)

    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO predictions
        (news, prediction, confidence)

        VALUES (?, ?, ?)
    """, (news, prediction, confidence))

    connection.commit()
    connection.close()

    print("✅ Prediction Saved")


# Get all saved predictions
def get_predictions():

    connection = sqlite3.connect(DATABASE)

    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            id,
            news,
            prediction,
            confidence,
            created_at
        FROM predictions
        ORDER BY id DESC
    """)

    predictions = cursor.fetchall()

    connection.close()

    return predictions