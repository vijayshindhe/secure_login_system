# 🔐 Secure Login System

A secure web-based authentication system developed using **Flask**, **SQLite**, **Bootstrap**, and **bcrypt**. The project demonstrates modern authentication techniques, secure password storage, session management, and protection against common web application attacks.

---

## 📌 Project Overview

The Secure Login System provides a secure authentication mechanism for web applications by implementing industry-standard security practices. Users can register, log in, access protected pages, and log out securely. Passwords are hashed using **bcrypt** before being stored in the database, ensuring that sensitive credentials are never saved in plain text.

This project was developed to demonstrate secure coding practices in Flask and serves as a practical example of authentication and authorization in modern web development.

---

## ✨ Features

* User Registration
* Secure User Login
* Password Hashing using bcrypt
* SQLite Database Integration
* Session Management with Flask-Login
* Secure Logout
* Input Validation
* SQL Injection Protection using SQLAlchemy ORM
* Responsive User Interface with Bootstrap
* Password Visibility Toggle

---

## 🛡️ Security Features

* Password hashing using **bcrypt**
* SQL Injection prevention through SQLAlchemy ORM
* Secure session management
* Protected routes for authenticated users
* Input validation
* Password confirmation during registration
* Secure logout functionality

---

## 🛠️ Technology Stack

### Backend

* Python
* Flask
* Flask-Login
* Flask-Bcrypt
* SQLAlchemy
* Flask-WTF

### Frontend

* HTML5
* CSS3
* Bootstrap 5
* JavaScript

### Database

* SQLite

---

## 📁 Project Structure

```text
secure-login-system/
│
├── app.py
├── models.py
├── forms.py
├── requirements.txt
├── database.db
│
├── templates/
│   └── index.html
│
├── static/
│   ├── style.css
│   └── script.js
│
└── README.md
```

---

## ⚙️ Installation

### Clone the repository

```bash
git clone https://github.com/vijayshindhe/secure_login_system.git
```

### Navigate to the project folder

```bash
cd secure-login-system
```

### Create a virtual environment

```bash
python3 -m venv venv
```

### Activate the virtual environment

#### macOS/Linux

```bash
source venv/bin/activate
```

#### Windows

```bash
venv\Scripts\activate
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Run the application

```bash
python app.py
```

Open your browser and visit:

```text
http://127.0.0.1:5000
```

If port **5000** is already in use, update `app.py` to use another port (for example, `5001`) and open:

```text
http://127.0.0.1:5001
```

---

## 📷 Screenshots

Add screenshots of the following pages:

* Home Page
* Login Page
* Registration Page
* Successful Login
* Dashboard
* SQLite Database
* Project Folder Structure

---

## 🔄 Project Workflow

1. User registers a new account.
2. Application validates the input.
3. Password is hashed using bcrypt.
4. User information is stored in SQLite.
5. User logs in with valid credentials.
6. Flask verifies the password hash.
7. A secure session is created.
8. Authenticated users access protected pages.
9. User logs out, ending the session.

---

## 🎯 Learning Outcomes

Through this project, I gained practical experience with:

* Flask web development
* Secure authentication
* Password hashing using bcrypt
* Session management
* SQLAlchemy ORM
* SQLite database integration
* Input validation
* Secure coding practices
* Web application security concepts

---

## 🚀 Future Enhancements

* Two-Factor Authentication (2FA)
* Email Verification
* Password Reset via Email
* Google OAuth Login
* GitHub OAuth Login
* Account Lockout after Multiple Failed Attempts
* Login Activity Logs
* CAPTCHA Integration
* Docker Deployment
* PostgreSQL Support
* JWT Authentication for APIs

---

## 📚 References

* Flask Documentation
* Flask-Login Documentation
* Flask-Bcrypt Documentation
* SQLAlchemy Documentation
* SQLite Documentation
* OWASP Top 10 Web Application Security Risks

---

## 👨‍💻 Author

**Vijay Kumar Shindhe**

Cybersecurity Enthusiast | Python Developer | Flask Developer

---

## 📄 License

This project is developed for educational and learning purposes.
