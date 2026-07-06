from flask import Flask, render_template,request
from flask import jsonify
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS

app = Flask(__name__)

CORS(app)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///site.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

class User(db.Model):
    id = db.Column(db.Integer, primary_key = True)
    username = db.Column(db.String(20))
    email = db.Column(db.String(120))
    password = db.Column(db.String(20))
    role = db.Column(db.String(20))
    verified = db.Column(db.Boolean, default=False)
    
class treking_table(db.Model):
    id = db.Column(db.Integer, primary_key = True)
    name = db.Column(db.String(20), nullable = False)
    location = db.Column(db.String(100), nullable = False)
    slots = db.Column(db.Integer, nullable = False)
    status = db.Column(db.String(20), nullable = False)
    duration = db.Column(db.String(20), nullable = False)
    coordinator_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable = False)
    bookings = db.relationship('booking', backref='trek', cascade = "all, delete-orphan", lazy=True)
    coordinator = db.relationship('User', backref='coordinated_treks')
    
    


class booking(db.Model):
    id = db.Column(db.Integer, primary_key = True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable = False)
    treking_table_id = db.Column(db.Integer, db.ForeignKey('treking_table.id'), nullable = False)
    user = db.relationship('User', backref='bookings')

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
    


# @app.route('/')
# def home():
#     return render_template('index.html')

@app.route('/login', methods=['POST'])
def login():
    if request.method == "POST":
        
        data = request.get_json()

        username = data.get('username').strip()
        password = data.get('password').strip() 
        print(username, password)
        
        user = User.query.filter_by(username=username).first()
        print(user)
        print('should be user')
        if user and user.password == password:
            return jsonify({
            "user": {
                "id": user.id,
                "username": user.username,
                "email": user.email,
                "role": user.role
            }
        }), 200
        else:
            return jsonify({"error": "Invalid credentials"}), 401
    

# @app.route('/register', methods = ['GET', 'POST'])
# def register():
#     if request.method == 'POST':
#         username = request.form['username']
#         password = request.form['password']
#         role = request.form['role']
#         print(username, password, role)
#     return render_template('register.html')
    
@app.route('/register', methods = [ 'POST'])
def register():
    if request.method == 'POST':
        
        data = request.get_json()
        username = data.get('username')
        password = data.get('password')
        email = data.get('email')
        role = 'user'
        
        if not all ([username, password, role]):
            return jsonify({'error': 'Missing required fields'}), 400
        if User.query.filter_by(username=username).first():
            return jsonify({'error': 'Username already exists'}), 400
        if User.query.filter_by(email=email).first():
            return jsonify({'error': 'Email already exists'}), 400
        new_user = User(username=username, password=password, email=email, role=role)
        db.session.add(new_user)
        db.session.commit()
    return jsonify({'message': 'User registered successfully'}), 201

@app.route('/add_staff', methods = [ 'POST'])
def add_staff():
    if request.method == 'POST':
        data = request.get_json()
        username = data.get('username')
        email = data.get('email')
        password = data.get('password')
        role = 'staff'

        if not all ([username, email, password, role]):
            return jsonify({'error': 'Missing required fields'}), 400

        if User.query.filter_by(username=username).first():
            return jsonify({'error': 'Username already exists'}), 400

        if User.query.filter_by(email=email).first():
            return jsonify({'error': 'Email already exists'}), 400

        new_user = User(username=username, email=email, password=password, role=role)
        db.session.add(new_user)
        db.session.commit()

    return jsonify({'message': 'Staff added successfully'}), 201

# @app.route('/profile')
# def profile():
#     return render_template('profile.html')


# @app.route('/treks')
# def treks():
#     return render_template('treks.html')


# @app.route('/booking')
# def booking_page():
#     return render_template('booking.html')


# @app.route('/payment')
# def payment():
#     return render_template('payment.html')


# @app.route('/feedback')
# def feedback():
#     return render_template('feedback.html')


if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug = True)