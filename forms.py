from flask_wtf import FlaskForm
from wtforms import (
    StringField,
    PasswordField,
    SubmitField
)
from wtforms.validators import (
    DataRequired,
    Length,
    Email,
    EqualTo,
    ValidationError
)
import re


class RegistrationForm(FlaskForm):

    username = StringField(
        "Username",
        validators=[
            DataRequired(),
            Length(min=3, max=20)
        ]
    )

    email = StringField(
        "Email",
        validators=[
            DataRequired(),
            Email()
        ]
    )

    password = PasswordField(
        "Password",
        validators=[
            DataRequired(),
            Length(min=8)
        ]
    )

    confirm_password = PasswordField(
        "Confirm Password",
        validators=[
            DataRequired(),
            EqualTo("password")
        ]
    )

    submit = SubmitField("Register")

    # Password Strength Validation
    def validate_password(self, password):

        pwd = password.data

        if not re.search(r"[A-Z]", pwd):
            raise ValidationError(
                "Password must contain at least one uppercase letter."
            )

        if not re.search(r"[a-z]", pwd):
            raise ValidationError(
                "Password must contain at least one lowercase letter."
            )

        if not re.search(r"\d", pwd):
            raise ValidationError(
                "Password must contain at least one number."
            )

        if not re.search(r"[!@#$%^&*(),.?\":{}|<>]", pwd):
            raise ValidationError(
                "Password must contain at least one special character."
            )


class LoginForm(FlaskForm):

    email = StringField(
        "Email",
        validators=[
            DataRequired(),
            Email()
        ]
    )

    password = PasswordField(
        "Password",
        validators=[
            DataRequired()
        ]
    )

    submit = SubmitField("Login")


class TwoFactorVerifyForm(FlaskForm):

    otp_code = StringField(
        "Authentication Code",
        validators=[
            DataRequired(message="Verification code is required."),
            Length(min=6, max=6, message="Code must be exactly 6 digits.")
        ]
    )

    submit = SubmitField("Verify Code")

    def validate_otp_code(self, otp_code):
        if not re.match(r"^\d{6}$", otp_code.data.strip()):
            raise ValidationError("Code must consist of 6 numeric digits.")


class TwoFactorSetupForm(FlaskForm):

    otp_code = StringField(
        "6-Digit Verification Code",
        validators=[
            DataRequired(message="Please enter the 6-digit code from your authenticator app."),
            Length(min=6, max=6, message="Code must be exactly 6 digits.")
        ]
    )

    submit = SubmitField("Verify & Enable 2FA")

    def validate_otp_code(self, otp_code):
        if not re.match(r"^\d{6}$", otp_code.data.strip()):
            raise ValidationError("Code must consist of 6 numeric digits.")


class TwoFactorDisableForm(FlaskForm):

    password = PasswordField(
        "Current Password",
        validators=[
            DataRequired(message="Password is required to disable 2FA.")
        ]
    )

    submit = SubmitField("Disable 2FA")