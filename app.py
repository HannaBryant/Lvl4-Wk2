from flask import Flask, request, jsonify
import psycopg2
import database_config

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({"message": "Server Online"}), 200

@app.route("/get_persons")
def get_persons():
    conn = database_config.get_connection()
    cur = conn.cursor()
    cur.execute("""select * from persons""")
    row = cur.fetchall()
    cur.close()
    conn.close()
    return jsonify (list(row))

@app.route("/add_person", methods=["POST"])
def add_person():
    data = request.get_json()

    conn = database_config.get_connection()
    cur = conn.cursor()
 
    cur.execute("""
             insert into persons (first_name, last_name, address, age)
             values
              (%s, %s, %s, %s)
             """, 
             ( data["first_name"], data["last_name"], data["address"], data["age"] ))
    conn.commit()
    cur.close()
    conn.close()
    return jsonify({"message": "Person Added"})

if __name__ == "__main__":
    app.run(debug=True)
