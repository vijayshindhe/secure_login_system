from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin
import pyotp

db = SQLAlchemy()


class User(db.Model, UserMixin):
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)

    username = db.Column(
        db.String(30),
        nullable=False
    )

    email = db.Column(
        db.String(120),
        unique=True,
        nullable=False
    )

    password = db.Column(
        db.String(200),
        nullable=False
    )

    two_factor_enabled = db.Column(
        db.Boolean,
        default=False,
        nullable=False
    )

    two_factor_secret = db.Column(
        db.String(32),
        nullable=True
    )

    def get_totp_uri(self):
        """Generate the TOTP provisioning URI for QR code generation."""
        if not self.two_factor_secret:
            return None
        return pyotp.totp.TOTP(self.two_factor_secret).provisioning_uri(
            name=self.email,
            issuer_name="SecureLoginSystem"
        )

    def verify_totp(self, token):
        """Verify a 6-digit TOTP token with 1 time-step (30s) tolerance."""
        if not self.two_factor_secret or not token:
            return False
        totp = pyotp.TOTP(self.two_factor_secret)
        return totp.verify(token.strip(), valid_window=1)

    def __repr__(self):
        return f"User('{self.username}', '{self.email}')"