
import os

from flask import Flask, jsonify, request, render_template, redirect, url_for, flash
from flask_mail import Mail, Message
from dotenv import load_dotenv


# Zugangsdaten aus der .env-Datei laden
load_dotenv()

app = Flask(__name__)

# E-Mail-Einstellungen
app.config["SECRET_KEY"] = os.getenv("SECRET_KEY")
app.config["MAIL_SERVER"] = "smtp.gmail.com"
app.config["MAIL_PORT"] = 587
app.config["MAIL_USE_TLS"] = True
app.config["MAIL_USE_SSL"] = False
app.config["MAIL_USERNAME"] = os.getenv("MAIL_USERNAME")
app.config["MAIL_PASSWORD"] = os.getenv("MAIL_PASSWORD")
app.config["MAIL_DEFAULT_SENDER"] = os.getenv("MAIL_DEFAULT_SENDER")

mail = Mail(app)


# Startseite
@app.route("/")
def index():
    return render_template("index.html")


# Leistungen
@app.route("/leistungen")
def leistungen():
    return render_template("leistungen.html")


# Vorgehensweise
@app.route("/vorgehensweise")
def vorgehensweise():
    return render_template("vorgehensweise.html")


# Über mich
@app.route("/ueber-mich")
def ueber_mich():
    return render_template("ueber-mich.html")


# Kontaktformular
@app.route("/kontakt", methods=["GET", "POST"])
def kontakt():

    if request.method == "POST":

        # Einfache Spam-Erkennung (Honeypot)
        website = request.form.get("website", "").strip()

        if website:
            return redirect(url_for("kontakt"))

        # Formulardaten auslesen
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip()
        subject = request.form.get("subject", "").strip()
        message = request.form.get("message", "").strip()

        # Pflichtfelder prüfen
        if not all([name, email, subject, message]):
            flash("Bitte füllen Sie alle Felder aus.", "error")
            return redirect(url_for("kontakt"))

        # Länge der Eingaben begrenzen
        if (
            len(name) > 100
            or len(email) > 254
            or len(subject) > 150
            or len(message) > 5000
        ):
            flash("Ein oder mehrere Felder sind zu lang.", "error")
            return redirect(url_for("kontakt"))

        # E-Mail-Adresse grob prüfen
        if "@" not in email or "." not in email.split("@")[-1]:
            flash("Bitte geben Sie eine gültige E-Mail-Adresse ein.", "error")
            return redirect(url_for("kontakt"))

        # E-Mail erstellen
        email_message = Message(
            subject=f"Kontaktanfrage: {subject}",
            recipients=[os.getenv("CONTACT_RECIPIENT")],
            reply_to=email,
            body=f"""
Neue Kontaktanfrage über deine Website

Name: {name}
E-Mail: {email}
Betreff: {subject}

Nachricht:
{message}
"""
        )

        # E-Mail versenden
        try:
            mail.send(email_message)
            flash(
                "Vielen Dank! Deine Nachricht wurde erfolgreich gesendet.",
                "success"
            )

        except Exception:
            app.logger.exception(
                "Fehler beim Versenden der Kontaktanfrage."
            )
            flash(
                "Deine Nachricht konnte leider nicht gesendet werden. "
                "Bitte versuche es später erneut.",
                "error"
            )

        return redirect(url_for("kontakt"))

    return render_template("kontakt.html")

@app.route("/datenschutz")
def datenschutz():
    return render_template("datenschutz.html")

@app.route("/impressum")
def impressum():
    return render_template("impressum.html")


# KI-Chat (aktuell noch eine einfache Platzhalterfunktion)
@app.route("/api/chat", methods=["POST"])
def chat():
    data = request.get_json()
    message = data.get("message", "")

    return jsonify({
        "reply": f"Du hast geschrieben: {message}"
    })


if __name__ == "__main__":
    app.run(debug=True)
