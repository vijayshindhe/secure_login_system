# 🔐 Secure Login System with Two-Factor Authentication (2FA)

A secure web-based authentication system developed using **Flask**, **SQLite**, **Bootstrap**, **bcrypt**, and **TOTP 2FA (pyotp / qrcode)**. The project demonstrates modern authentication techniques, secure password storage, session management, Two-Factor Authentication via Authenticator Apps, and protection against common web application attacks.

---

## 📌 Project Overview

The Secure Login System provides an enterprise-grade authentication mechanism for web applications by implementing industry-standard security practices:
- **Primary Authentication**: Bcrypt-salted password hashing and validation.
- **Secondary Authentication (2FA)**: Time-based One-Time Password (TOTP, RFC 6238) compatible with Google Authenticator, Microsoft Authenticator, Authy, and Apple Passwords.
- **Self-Contained Security**: QR code generation is performed strictly in-memory without external third-party API dependencies to prevent credential and metadata leakage.

---

## ✨ Features

* **User Registration & Validation**: Email uniqueness check, password complexity enforcement.
* **Secure User Login**: Dual-stage authentication supporting optional or required 2FA.
* **Two-Factor Authentication (2FA)**:
  * In-memory Base64 QR code provisioning.
  * Secret key manual entry with one-click clipboard copy.
  * 6-digit TOTP verification with time drift tolerance.
  * 2FA Enable/Disable management with password confirmation.
* **Password Hashing using bcrypt**: Adaptive cryptographic salt hashing.
* **SQLite Database Integration**: ORM-backed persistence with automatic schema migration.
* **Session Management with Flask-Login**: HTTPOnly session cookies and login protection.
* **SQL Injection Protection**: Parameterized queries via SQLAlchemy ORM.
* **Responsive User Interface**: Clean Bootstrap 5 interface with dark navbar and cybersecurity styling.
* **Password Visibility Toggle**: Interactive show/hide password buttons.

---

## 🛡️ Security Features

* **Password Hashing**: Bcrypt salt rounds ensuring resilience against dictionary and rainbow table attacks.
* **Two-Factor Authentication (TOTP)**: RFC 6238 compliant 30-second rotating verification codes.
* **SQL Injection Prevention**: 100% SQLAlchemy ORM queries (zero raw SQL).
* **Session Security**: Session fixation protection and HTTPOnly cookies.
* **CSRF Protection**: Integrated WTForms CSRF token protection.
* **Input Sanitization & Normalization**: Case-insensitive email normalization and whitespace stripping.
* **Password Complexity Enforcement**: Requires minimum 8 characters, uppercase, lowercase, numbers, and special characters.

---

## 🛠️ Technology Stack

### Backend
* **Python 3.14+**
* **Flask**: Web framework
* **Flask-Login**: User session management
* **Flask-Bcrypt**: Password hashing
* **Flask-WTF / WTForms**: Form handling and CSRF validation
* **SQLAlchemy / Flask-SQLAlchemy**: ORM database layer
* **pyotp**: TOTP RFC 6238 token generation and verification
* **qrcode & Pillow**: In-memory QR code image generation

### Frontend
* **HTML5 / CSS3**
* **Bootstrap 5.3**
* **Bootstrap Icons 1.11**
* **Vanilla JavaScript**

### Database
* **SQLite 3**

---

## 📁 Project Structure

```text
secure-login-system/
│
├── app.py                     # Main application routes & 2FA handlers
├── models.py                  # User database model & TOTP methods
├── forms.py                   # WTForms definitions & password/OTP validators
├── requirements.txt           # Project dependencies
├── database.db                # SQLite database (instance/database.db)
│
├── templates/
│   ├── index.html             # Landing page & quick login/register modal
│   ├── login.html             # Login credentials page
│   ├── register.html          # Registration with password complexity meter
│   ├── dashboard.html         # User dashboard & 2FA status management
│   ├── 2fa_setup.html         # 2FA setup with QR code & secret key
│   ├── 2fa_verify.html        # 2FA 6-digit OTP verification prompt
│   └── 2fa_disable.html       # 2FA disable confirmation page
│
└── README.md                  # Project documentation
```

---

## ⚙️ Installation & Setup

### 1. Clone the repository
```bash
git clone https://github.com/vijayshindhe/secure_login_system.git
cd secure-login-system
```

### 2. Create and activate a virtual environment
```bash
# macOS / Linux
python3 -m venv venv
source venv/bin/activate

# Windows
python -m venv venv
venv\Scripts\activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Run the application
```bash
python app.py
```

Open your browser and visit: `http://127.0.0.1:5002`

---

## 🔄 Authentication Workflow

```
[ Register / Create Account ]
            │
            ▼
     [ Login Page ]
            │
     (Verify Email + Password)
            │
    ┌───────┴──────────────────┐
    ▼                          ▼
[ 2FA Disabled ]       [ 2FA Enabled ]
    │                          │
    │                   Prompt for 6-Digit TOTP Code
    │                          │
    │                   (Verify Authenticator App)
    │                          │
    └───────────┬──────────────┘
                ▼
        [ User Dashboard ]
                │
     ┌──────────┴──────────┐
     ▼                     ▼
[ Enable 2FA ]       [ Disable 2FA ]
(Scan QR Code &       (Verify Account
 Verify 6-digit OTP)   Password)
```

---

## 🎯 Learning Outcomes

Through this project, practical experience was gained in:
* Implementing multi-factor authentication (MFA/2FA) workflows.
* Integrating RFC 6238 Time-based One-Time Passwords (TOTP).
* Cryptographic password storage and salt generation.
* Safeguarding sessions against hijacking and fixation.
* Building secure full-stack Python Flask web applications.

---

## 👨‍💻 Author

**Vijay Kumar Shindhe**  
Cybersecurity Enthusiast | Python Developer | Flask Developer

---

## 📄 License

This project is developed for educational and learning purposes.

