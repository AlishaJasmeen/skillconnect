from flask import Flask, render_template, request, redirect, url_for, session, flash
import sqlite3
import os
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.secret_key = os.urandom(24)  # Generate a random secret key for session management

# Database helper functions
def get_db_connection():
    conn = sqlite3.connect('users.db')
    conn.row_factory = sqlite3.Row  # This enables column access by name
    return conn

def init_db():
    conn = get_db_connection()
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS users
                 (id INTEGER PRIMARY KEY AUTOINCREMENT,
                  name TEXT, 
                  email TEXT UNIQUE, 
                  mobile TEXT, 
                  role TEXT, 
                  branch TEXT, 
                  password TEXT,
                  address TEXT)''')
    conn.commit()
    conn.close()

# Initialize the database when the app starts
init_db()

@app.route('/')
def index():
    return render_template('registration.html')

@app.route('/register', methods=['POST'])
def register():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        mobile = request.form['mobile']
        role = request.form['role']
        branch = request.form['branch']
        password = request.form['pwd']
        address = request.form['address']
        
        # Hash the password for security
        hashed_password = generate_password_hash(password)
        
        conn = get_db_connection()
        c = conn.cursor()
        
        try:
            # Check if email already exists
            c.execute("SELECT * FROM users WHERE email = ?", (email,))
            if c.fetchone():
                conn.close()
                flash('Email already registered. Please login instead.')
                return redirect(url_for('login'))
            
            # Insert new user
            c.execute("INSERT INTO users (name, email, mobile, role, branch, password, address) VALUES (?, ?, ?, ?, ?, ?, ?)",
                      (name, email, mobile, role, branch, hashed_password, address))
            conn.commit()
            conn.close()
            flash('Registration successful! Please login.')
            return redirect(url_for('login'))
        except sqlite3.Error as e:
            conn.close()
            flash(f'An error occurred: {e}')
            return redirect(url_for('index'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']
        
        conn = get_db_connection()
        c = conn.cursor()
        c.execute("SELECT * FROM users WHERE email = ?", (email,))
        user = c.fetchone()
        conn.close()
        
        # Check if user exists and password is correct
        if user and check_password_hash(user['password'], password):
            # Store user information in session
            session['user_id'] = user['id']
            session['name'] = user['name']
            session['role'] = user['role']
            session['email'] = user['email']
            session['branch'] = user['branch']
            
            # Redirect based on user role
            return redirect(url_for('portal'))
        else:
            flash('Invalid email or password. Please try again.')
    
    return render_template('login.html')

@app.route('/logout')
def logout():
    # Clear the session
    session.clear()
    flash('You have been logged out.')
    return redirect(url_for('login'))

@app.route('/portal')
def portal():
    # Check if user is logged in
    if 'user_id' not in session:
        flash('Please login to access the portal.')
        return redirect(url_for('login'))
    
    return render_template('portal.html')

@app.route('/profile')
def profile():
    # Check if user is logged in
    if 'user_id' not in session:
        flash('Please login to access your profile.')
        return redirect(url_for('login'))
    
    # Get user details from database
    conn = get_db_connection()
    c = conn.cursor()
    c.execute("SELECT * FROM users WHERE id = ?", (session['user_id'],))
    user = c.fetchone()
    conn.close()
    
    if user:
        return render_template('userprofile.html', 
                             name=user['name'], 
                             email=user['email'], 
                             contact=user['mobile'], 
                             role=user['role'], 
                             branch=user['branch'],
                             address=user['address'])
    else:
        flash('User not found.')
        return redirect(url_for('login'))

@app.route('/success')
def success():
    return "Registration successful!"

if __name__ == "__main__":
    app.run(debug=True)