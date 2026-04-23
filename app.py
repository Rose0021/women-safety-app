from flask import Flask, render_template, request, redirect, session
import smtplib

app = Flask(__name__)
app.secret_key = "secret123"

users = {}

# 🔐 LOGIN
@app.route('/', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        if username in users and users[username] == password:
            session['user'] = username
            return redirect('/home')
        else:
            return "Invalid Credentials"

    return render_template('login.html')


# 📝 SIGNUP
@app.route('/signup', methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        users[username] = password
        return redirect('/')

    return render_template('signup.html')


# 🏠 HOME PAGE
@app.route('/home')
def home():
    if 'user' not in session:
        return redirect('/')

    return render_template('index.html')


# 🚨 NORMAL ALERT (EMAIL)
@app.route('/send_alert', methods=['POST'])
def send_alert():
    if 'user' not in session:
        return "Unauthorized"

    try:
        sender_email = "bikelover2580@gmail.com"
        receiver_email = "soulmock0211@gmail.com"
        password = "fkkrlbawtsojkwbl"

        message = "EMERGENCY! I need help!"

        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        server.login(sender_email, password)
        server.sendmail(sender_email, receiver_email, message)
        server.quit()

        return "Alert Sent!"
    except Exception as e:
        return str(e)


# 📍 LOCATION ALERT
@app.route('/send_location', methods=['POST'])
def send_location():
    if 'user' not in session:
        return "Unauthorized"

    data = request.get_json()
    lat = data['latitude']
    lon = data['longitude']

    location_link = f"https://www.google.com/maps?q={lat},{lon}"

    sender_email = "bikelover2580@gmail.com"
    receiver_email = "soulmock0211@gmail.com"
    password = "fkkrlbawtsojkwbl"

    message = f"EMERGENCY! My location: {location_link}"

    try:
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        server.login(sender_email, password)
        server.sendmail(sender_email, receiver_email, message)
        server.quit()

        return "Location Sent!"
    except Exception as e:
        return str(e)


# ▶️ RUN APP
if __name__ == "__main__":
    app.run()