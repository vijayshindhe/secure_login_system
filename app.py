from flask import Flask, render_template, redirect, url_for, flash, request, session
from flask_sqlalchemy import SQLAlchemy
from flask_bcrypt import Bcrypt
from flask_login import LoginManager, login_user, logout_user, login_required, current_user
import pyotp
import qrcode
import io
import base64
from sqlalchemy import inspect, text

from forms import (
    RegistrationForm,
    LoginForm,
    TwoFactorVerifyForm,
    TwoFactorSetupForm,
    TwoFactorDisableForm
)
from models import db, User

app = Flask(__name__)

app.config['SECRET_KEY'] = 'your_secret_key_here'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)
bcrypt = Bcrypt(app)

login_manager = LoginManager(app)
login_manager.login_view = 'login'
login_manager.login_message_category = 'info'


@login_manager.user_loader
def load_user(user_id):
    return db.session.get(User, int(user_id))



def init_db():
    """Ensure database tables and columns for 2FA exist."""
    with app.app_context():
        db.create_all()
        inspector = inspect(db.engine)
        if 'users' in inspector.get_table_names():
            columns = [col['name'] for col in inspector.get_columns('users')]
            with db.engine.connect() as conn:
                if 'two_factor_enabled' not in columns:
                    conn.execute(text('ALTER TABLE users ADD COLUMN two_factor_enabled BOOLEAN DEFAULT 0'))
                if 'two_factor_secret' not in columns:
                    conn.execute(text('ALTER TABLE users ADD COLUMN two_factor_secret VARCHAR(32)'))
                conn.commit()


init_db()


@app.route('/')
def home():
    if current_user.is_authenticated:
        return redirect(url_for('dashboard'))
    return render_template('index.html')


@app.route('/register', methods=['GET', 'POST'])
def register():
    if current_user.is_authenticated:
        return redirect(url_for('dashboard'))

    form = RegistrationForm()

    if form.validate_on_submit():
        normalized_email = form.email.data.strip().lower()
        existing_email = User.query.filter_by(email=normalized_email).first()

        if existing_email:
            flash("Email already exists.", "danger")
            return redirect(url_for('register'))

        hashed_password = bcrypt.generate_password_hash(
            form.password.data
        ).decode('utf-8')

        user = User(
            username=form.username.data.strip(),
            email=normalized_email,
            password=hashed_password,
            two_factor_enabled=False
        )

        db.session.add(user)
        db.session.commit()

        flash("Registration Successful! Please Login.", "success")
        return redirect(url_for('login'))

    elif request.method == 'POST' and form.errors:
        for field, errors in form.errors.items():
            for error in errors:
                flash(f"{error}", "danger")

    return render_template('register.html', form=form)


@app.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('dashboard'))

    form = LoginForm()

    if form.validate_on_submit():
        normalized_email = form.email.data.strip().lower()
        user = User.query.filter_by(email=normalized_email).first()

        if user and bcrypt.check_password_hash(user.password, form.password.data):
            if user.two_factor_enabled:
                # 2FA is active: store temporary user id in session
                session['2fa_user_id'] = user.id
                flash("Two-Factor Authentication required. Please enter your 6-digit code.", "info")
                return redirect(url_for('two_factor_verify'))
            else:
                login_user(user)
                flash("Login Successful!", "success")
                return redirect(url_for('dashboard'))
        else:
            flash("Invalid Email or Password", "danger")

    elif request.method == 'POST' and form.errors:
        for field, errors in form.errors.items():
            for error in errors:
                flash(f"{error}", "danger")

    return render_template('login.html', form=form)


@app.route('/2fa/verify', methods=['GET', 'POST'])
def two_factor_verify():
    if current_user.is_authenticated:
        return redirect(url_for('dashboard'))

    user_id = session.get('2fa_user_id')
    if not user_id:
        flash("Please log in with your email and password first.", "warning")
        return redirect(url_for('login'))

    user = db.session.get(User, user_id)

    if not user or not user.two_factor_enabled:
        session.pop('2fa_user_id', None)
        return redirect(url_for('login'))

    form = TwoFactorVerifyForm()

    if form.validate_on_submit():
        otp = form.otp_code.data.strip()
        if user.verify_totp(otp):
            session.pop('2fa_user_id', None)
            login_user(user)
            flash(f"2FA verification successful! Welcome back, {user.username}.", "success")
            return redirect(url_for('dashboard'))
        else:
            flash("Invalid or expired 2FA code. Please check your authenticator app and try again.", "danger")

    elif request.method == 'POST' and form.errors:
        for field, errors in form.errors.items():
            for error in errors:
                flash(f"{error}", "danger")

    return render_template('2fa_verify.html', form=form, user=user)


@app.route('/2fa/setup', methods=['GET', 'POST'])
@login_required
def two_factor_setup():
    if current_user.two_factor_enabled:
        flash("Two-Factor Authentication is already active on your account.", "info")
        return redirect(url_for('dashboard'))

    if 'setup_2fa_secret' not in session:
        session['setup_2fa_secret'] = pyotp.random_base32()

    secret = session['setup_2fa_secret']
    totp_uri = pyotp.totp.TOTP(secret).provisioning_uri(
        name=current_user.email,
        issuer_name="SecureLoginSystem"
    )

    # In-memory QR code generation (No external CDN leakage)
    qr_img = qrcode.make(totp_uri)
    buf = io.BytesIO()
    qr_img.save(buf, format='PNG')
    qr_base64 = base64.b64encode(buf.getvalue()).decode('utf-8')

    form = TwoFactorSetupForm()

    if form.validate_on_submit():
        otp = form.otp_code.data.strip()
        totp = pyotp.TOTP(secret)
        if totp.verify(otp, valid_window=1):
            current_user.two_factor_secret = secret
            current_user.two_factor_enabled = True
            db.session.commit()
            session.pop('setup_2fa_secret', None)
            flash("Two-Factor Authentication enabled successfully! Your account is now extra secure.", "success")
            return redirect(url_for('dashboard'))
        else:
            flash("Invalid code. Please ensure your device clock is synced and enter the 6-digit code again.", "danger")

    elif request.method == 'POST' and form.errors:
        for field, errors in form.errors.items():
            for error in errors:
                flash(f"{error}", "danger")

    return render_template(
        '2fa_setup.html',
        form=form,
        qr_base64=qr_base64,
        secret=secret
    )


@app.route('/2fa/disable', methods=['GET', 'POST'])
@login_required
def two_factor_disable():
    if not current_user.two_factor_enabled:
        flash("Two-Factor Authentication is not currently enabled.", "info")
        return redirect(url_for('dashboard'))

    form = TwoFactorDisableForm()

    if form.validate_on_submit():
        if bcrypt.check_password_hash(current_user.password, form.password.data):
            current_user.two_factor_enabled = False
            current_user.two_factor_secret = None
            db.session.commit()
            session.pop('setup_2fa_secret', None)
            flash("Two-Factor Authentication has been successfully disabled.", "warning")
            return redirect(url_for('dashboard'))
        else:
            flash("Incorrect password. Two-Factor Authentication was not disabled.", "danger")

    elif request.method == 'POST' and form.errors:
        for field, errors in form.errors.items():
            for error in errors:
                flash(f"{error}", "danger")

    return render_template('2fa_disable.html', form=form)


@app.route('/dashboard')
@login_required
def dashboard():
    return render_template('dashboard.html')


@app.route('/logout')
@login_required
def logout():
    session.pop('2fa_user_id', None)
    session.pop('setup_2fa_secret', None)
    logout_user()
    flash("You have been logged out.", "info")
    return redirect(url_for('login'))


if __name__ == "__main__":
    app.run(debug=True, port=5002)