from flask import Flask, request, render_template
import psycopg2
import os

app = Flask(__name__)

# === Configuration de la base de données ===
DB_HOST = os.getenv("DB_HOST", "db-service")
DB_PORT = os.getenv("DB_PORT", "5432")
DB_USER = os.getenv("DB_USER", "appuser")
DB_PASSWORD = os.getenv("DB_PASSWORD", "apppassword")
DB_NAME = os.getenv("DB_NAME", "appdb")


# === Fonction de connexion à PostgreSQL ===
def get_db_connection():
    try:
        conn = psycopg2.connect(
            host=DB_HOST,
            port=DB_PORT,
            user=DB_USER,
            password=DB_PASSWORD,
            dbname=DB_NAME
        )
        return conn
    except Exception as e:
        print(f"❌ Erreur de connexion à la base de données : {e}")
        return None


# === Route principale ===
@app.route("/", methods=["GET", "POST"])
def index():
    msg = ""
    users = []

    conn = get_db_connection()
    if not conn:
        msg = "❌ Impossible de se connecter à la base de données."
        return render_template("index.html", users=users, msg=msg)

    try:
        cur = conn.cursor()

        # Création de la table si elle n’existe pas
        cur.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id SERIAL PRIMARY KEY,
                name VARCHAR(100),
                email VARCHAR(100)
            );
        """)
        conn.commit()

        # Si formulaire soumis
        if request.method == "POST":
            name = request.form.get("name")
            email = request.form.get("email")

            if name and email:
                cur.execute(
                    "INSERT INTO users (name, email) VALUES (%s, %s)",
                    (name, email)
                )
                conn.commit()
                msg = "✅ Données insérées avec succès."

        # Récupération des utilisateurs
        cur.execute("SELECT id, name, email FROM users ORDER BY id DESC;")
        users = cur.fetchall()

        cur.close()
        conn.close()

    except Exception as e:
        msg = f"❌ Erreur SQL : {e}"

    return render_template("index.html", users=users, msg=msg)


# === Point d’entrée ===
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)

