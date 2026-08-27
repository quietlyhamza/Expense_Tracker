from flask import Flask, request, jsonify
import mysql.connector
import os
from dotenv import load_dotenv
load_dotenv()
app = Flask(__name__)
def get_db_connection():
    connection = mysql.connector.connect(
        host=os.getenv('DB_HOST'),
        user=os.getenv('DB_USER'),
        password=os.getenv('DB_PASSWORD'),
        database=os.getenv('DB_NAME')
    )
    return connection
@app.route('/')
def home():
    return {"message": "Expense Tracker API is running!"}
# CREATE a new expense
@app.route('/expenses', methods=['POST'])
def add_expense():
    data = request.get_json()
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO EXPENSES (user_id, category_id, amount, date, note) VALUES (%s, %s, %s, %s, %s)",
        (data['user_id'], data['category_id'], data['amount'], data['date'], data.get('note', ''))
    )
    conn.commit()
    new_id = cursor.lastrowid
    cursor.close()
    conn.close()
    return jsonify({"status": "success", "id": new_id}), 201
# READ all expenses
@app.route('/expenses', methods=['GET'])
def get_expenses():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("""
        SELECT expenses.id, expenses.amount, expenses.date, expenses.note,
               categories.name AS category
        FROM EXPENSES expenses
        JOIN CATEGORIES categories ON expenses.category_id = categories.id
        ORDER BY expenses.date DESC
    """)
    results = cursor.fetchall()
    cursor.close()
    conn.close()
    return jsonify(results)
# UPDATE an expense
@app.route('/expenses/<int:expense_id>', methods=['PUT'])
def update_expense(expense_id):
    data = request.get_json()
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        "UPDATE EXPENSES SET amount = %s, category_id = %s, date = %s, note = %s WHERE id = %s",
        (data['amount'], data['category_id'], data['date'], data.get('note', ''), expense_id)
    )
    conn.commit()
    rows_affected = cursor.rowcount
    cursor.close()
    conn.close()
    if rows_affected == 0:
        return jsonify({"status": "error", "message": "Expense not found"}), 404
    return jsonify({"status": "success", "message": "Expense updated"})
# DELETE an expense
@app.route('/expenses/<int:expense_id>', methods=['DELETE'])
def delete_expense(expense_id):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM EXPENSES WHERE id = %s", (expense_id,))
    conn.commit()
    rows_affected = cursor.rowcount
    cursor.close()
    conn.close()
    if rows_affected == 0:
        return jsonify({"status": "error", "message": "Expense not found"}), 404
    return jsonify({"status": "success", "message": "Expense deleted"})
# REPORT: total spend by category
@app.route('/reports/by-category', methods=['GET'])
def report_by_category():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("""
        SELECT categories.name AS category, SUM(expenses.amount) AS total
        FROM EXPENSES expenses
        JOIN CATEGORIES categories ON expenses.category_id = categories.id
        GROUP BY categories.name
        ORDER BY total DESC
    """)
    results = cursor.fetchall()
    cursor.close()
    conn.close()
    return jsonify(results)
# REPORT: monthly spend trend
@app.route('/reports/monthly', methods=['GET'])
def report_monthly():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("""
        SELECT DATE_FORMAT(date, '%Y-%m') AS month, SUM(amount) AS total
        FROM EXPENSES
        GROUP BY DATE_FORMAT(date, '%Y-%m')
        ORDER BY month ASC
    """)
    results = cursor.fetchall()
    cursor.close()
    conn.close()
    return jsonify(results)
if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
