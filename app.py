from flask import Flask, render_template, request, redirect, url_for, session, send_from_directory, flash
import sqlite3
import qrcode
import os
import uuid
from werkzeug.security import generate_password_hash, check_password_hash
from werkzeug.utils import secure_filename
from database import init_db, get_db_connection

app = Flask(__name__)
app.secret_key = os.environ.get('SECRET_KEY', 'dev_key_only_for_local_testing')
app.config['UPLOAD_FOLDER'] = 'static/qrcodes'
app.config['SIGNATURE_FOLDER'] = 'static/signatures'

# Ensure upload folders exist
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
os.makedirs(app.config['SIGNATURE_FOLDER'], exist_ok=True)

# Initialize DB on start
with app.app_context():
    init_db()
    # Seed Admin
    conn = get_db_connection()
    user = conn.execute('SELECT * FROM users WHERE username = ?', ('Santhosh',)).fetchone()
    if not user:
        hashed_pw = generate_password_hash('Santhosh23')
        conn.execute('INSERT INTO users (username, password) VALUES (?, ?)', ('Santhosh', hashed_pw))
        conn.commit()
    conn.close()

# --- ROUTES ---

@app.route('/')
def home():
    return render_template('verify.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        
        conn = get_db_connection()
        user = conn.execute('SELECT * FROM users WHERE username = ?', (username,)).fetchone()
        conn.close()
        
        if user and check_password_hash(user['password'], password):
            session['user_id'] = user['id']
            return redirect(url_for('dashboard'))
        else:
            flash('Invalid credentials')
            
    return render_template('login.html')

@app.route('/logout')
def logout():
    session.pop('user_id', None)
    return redirect(url_for('login'))

@app.route('/admin/dashboard')
def dashboard():
    if 'user_id' not in session:
        return redirect(url_for('login'))
        
    conn = get_db_connection()
    certs = conn.execute('SELECT * FROM certificates ORDER BY created_at DESC').fetchall()
    conn.close()
    return render_template('dashboard.html', certificates=certs)

@app.route('/generate_certificate', methods=['POST'])
def generate_certificate():
    if 'user_id' not in session:
        return redirect(url_for('login'))

    student_name = request.form['student_name']
    course_title = request.form['course_title']
    duration = request.form['duration']
    skills = request.form['skills']
    issue_date = request.form['issue_date']
    institution = request.form['authorized_institution']
    
    # Handle Signature Upload
    signature_file = request.files.get('signature')
    signature_filename = None
    if signature_file and signature_file.filename != '':
        filename = secure_filename(signature_file.filename)
        # Use a unique name to prevent collisions
        unique_sig_name = f"sig_{uuid.uuid4().hex[:8]}_{filename}"
        signature_path = os.path.join(app.config['SIGNATURE_FOLDER'], unique_sig_name)
        signature_file.save(signature_path)
        signature_filename = unique_sig_name

    # Generate Unique ID
    # Format: CERT-YYYY-UUID_SHORT
    unique_id = f"CERT-{uuid.uuid4().hex[:8].upper()}"

    # Generate QR Code
    # URL structure: http://host/verify/<id>
    # Note: In production http://localhost will change to domain
    verify_url = request.url_root + 'verify/' + unique_id
    
    qr = qrcode.QRCode(version=1, box_size=10, border=4)
    qr.add_data(verify_url)
    qr.make(fit=True)
    img = qr.make_image(fill_color="black", back_color="white")
    
    qr_filename = f"{unique_id}.png"
    qr_path = os.path.join(app.config['UPLOAD_FOLDER'], qr_filename)
    img.save(qr_path)
    
    # Save to DB
    conn = get_db_connection()
    conn.execute('''
        INSERT INTO certificates 
        (certificate_id, student_name, course_title, duration, skills, issue_date, authorized_institution, signature_image)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    ''', (unique_id, student_name, course_title, duration, skills, issue_date, institution, signature_filename))
    conn.commit()
    conn.close()
    
    flash(f'Certificate created successfully! ID: {unique_id}')
    return redirect(url_for('dashboard'))

@app.route('/verify', methods=['GET'])
def verify_search():
    cert_id = request.args.get('certificate_id')
    if cert_id:
        return redirect(url_for('verify_cert', certificate_id=cert_id))
    return render_template('verify.html')

@app.route('/verify/<certificate_id>')
def verify_cert(certificate_id):
    conn = get_db_connection()
    cert = conn.execute('SELECT * FROM certificates WHERE certificate_id = ?', (certificate_id,)).fetchone()
    conn.close()
    
    if cert:
        return render_template('result_valid.html', cert=cert)
    else:
        return render_template('result_invalid.html', cert_id=certificate_id)

@app.route('/certificate/view/<certificate_id>')
def view_certificate(certificate_id):
    # Publicly accessible view for the full certificate design
    conn = get_db_connection()
    cert = conn.execute('SELECT * FROM certificates WHERE certificate_id = ?', (certificate_id,)).fetchone()
    conn.close()
    
    if not cert:
        return "Certificate not found", 404
        
    return render_template('certificate.html', cert=cert)

if __name__ == '__main__':
    app.run(debug=True, port=5000)
