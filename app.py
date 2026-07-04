from flask import Flask, render_template,request

from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///site.db'
db = SQLAlchemy(app)

class User(db.Model):
    id = db.Column(db.Integer, primary_key = True)
    name = db.Column(db.String(20))
    email = db.Column(db.String(120))
    password = db.Column(db.String(20))
    role = db.Column(db.String(20))
    
class treking_table(db.Model):
    id = db.Column(db.Integer, primary_key = True)
    name = db.Column(db.String(20), nullable = False)
    location = db.Column(db.String(100), nullable = False)
    user_id = db.Column(
        db.Integer, 
        db.ForeignKey('user.id'), 
        nullable = False)
    


class booking(db.Model):
    id = db.Column(db.Integer, primary_key = True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable = False)
    treking_table_id = db.Column(db.Integer, db.ForeignKey('treking_table.id'), nullable = False)

class Profile(db.Model):
    id = db.Column(db.Integer, primary_key = True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable = False)
    bio = db.Column(db.String(200))
    age = db.Column(db.Integer)
    phone_number = db.Column(db.String(15))
    city = db.Column(db.String(50))
    alternate_contact = db.Column(db.String(120))
    alternate_email = db.Column(db.String(120))
    experience = db.Column(db.String(200))
    resume = db.Column(db.String(200))
    
class Feedback(db.Model):
    id = db.Column(db.Integer, primary_key = True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable = False)
    comment = db.Column(db.String(500))
    rating = db.Column(db.Integer)
    
class Payment(db.Model):
    id = db.Column(db.Integer, primary_key = True)
    booking_id = db.Column(db.Integer, db.ForeignKey('booking.id'), nullable = False)
    amount = db.Column(db.Float)
    payment_status = db.Column(db.DateTime)
    

class Medication(db.Model):
    id = db.Column(db.Integer, primary_key = True)
    name = db.Column(db.String(100), nullable = False)
    description = db.Column(db.String(500))
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable = False)
    


@app.route('/')
def home():
    return render_template('index.html')

@app.route('/login')
def login():
    return render_template('login.html')

@app.route('/register', methods = ['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        role = request.form['role']
        print(username, password, role)
    return render_template('register.html')

@app.route('/profile')
def profile():
    return render_template('profile.html')


@app.route('/treks')
def treks():
    return render_template('treks.html')


@app.route('/booking')
def booking_page():
    return render_template('booking.html')


@app.route('/payment')
def payment():
    return render_template('payment.html')


@app.route('/feedback')
def feedback():
    return render_template('feedback.html')


if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug = True)