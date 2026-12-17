from flask import Flask, request, jsonify
from flask_cors import CORS
from db_config import get_db_connection

app = Flask(__name__)
CORS(app)


@app.route("/")
def home():
    try:
        connection = get_db_connection()
        connection.close()
        return "NEXORA Backend is Running! MySQL Connected Successfully!"
    except Exception as error:
        return f"MySQL Connection Failed: {error}"


@app.route("/api/inquiries", methods=["POST"])
def add_inquiry():
    data = request.json

    try:
        connection = get_db_connection()
        cursor = connection.cursor()

        sql = """
        INSERT INTO inquiries
        (name, email, company, phone, service, message)
        VALUES (%s, %s, %s, %s, %s, %s)
        """

        values = (
            data.get("name"),
            data.get("email"),
            data.get("company"),
            data.get("phone"),
            data.get("service"),
            data.get("message")
        )

        cursor.execute(sql, values)
        connection.commit()

        cursor.close()
        connection.close()

        return jsonify({"message": "Inquiry saved successfully!"}), 201

    except Exception as error:
        return jsonify({"error": str(error)}), 500


@app.route("/api/inquiries", methods=["GET"])
def get_inquiries():
    try:
        connection = get_db_connection()
        cursor = connection.cursor(dictionary=True)

        cursor.execute("""
            SELECT id, name, email, company, phone,
                   service, message, status, created_at
            FROM inquiries
            ORDER BY created_at DESC
        """)

        inquiries = cursor.fetchall()

        cursor.close()
        connection.close()

        for item in inquiries:
            item["date"] = str(item["created_at"])
            item["created_at"] = str(item["created_at"])

        return jsonify(inquiries), 200

    except Exception as error:
        return jsonify({"error": str(error)}), 500

if __name__ == "__main__":
    app.run(debug=True)