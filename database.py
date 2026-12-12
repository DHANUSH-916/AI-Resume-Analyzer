import sqlite3
import json
import os

# Database file location
DB_PATH = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "resume_history.db"
)


# Connect to SQLite database
def get_connection():
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    return connection


# Create database table
def init_db():

    connection = get_connection()

    connection.execute("""
        CREATE TABLE IF NOT EXISTS analysis_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            report_id TEXT UNIQUE,
            resume_filename TEXT,
            job_description TEXT,
            match_score REAL,
            analysis_data TEXT,
            match_data TEXT,
            retrieved_chunks TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    connection.commit()
    connection.close()


# Save analysis results
def save_analysis(
    report_id,
    resume_filename,
    job_description,
    match_score,
    analysis_data,
    match_data,
    retrieved_chunks
):

    connection = get_connection()

    connection.execute("""
        INSERT INTO analysis_history (
            report_id,
            resume_filename,
            job_description,
            match_score,
            analysis_data,
            match_data,
            retrieved_chunks
        )
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (
        report_id,
        resume_filename,
        job_description,
        match_score,
        json.dumps(analysis_data),
        json.dumps(match_data),
        json.dumps(retrieved_chunks)
    ))

    connection.commit()
    connection.close()

    # Retrieve all previous analysis records
def get_all_history():

    connection = get_connection()

    records = connection.execute("""
        SELECT *
        FROM analysis_history
        ORDER BY created_at DESC
    """).fetchall()

    connection.close()

    return records

# Retrieve a particular analysis using report ID
def get_analysis_by_report_id(report_id):

    connection = get_connection()

    record = connection.execute("""
        SELECT *
        FROM analysis_history
        WHERE report_id = ?
    """, (report_id,)).fetchone()

    connection.close()

    return record

# Delete a particular analysis record
def delete_analysis(report_id):

    connection = get_connection()

    cursor = connection.execute("""
        DELETE FROM analysis_history
        WHERE report_id = ?
    """, (report_id,))

    connection.commit()

    deleted = cursor.rowcount > 0

    connection.close()

    return deleted