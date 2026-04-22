from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField
from wtforms.validators import DataRequired, Email, Regexp

class UserCreateForm(FlaskForm):
    name = StringField(
        "Name",
        validators=[
            DataRequired(message="Name is required")
        ]
    )

    email = StringField(
        "Email",
        validators=[
            DataRequired(message="Email is required"),
            Email(message="Invalid email address")
        ]
    )

    mobile = StringField(
        "Mobile",
        validators=[
            DataRequired(message="Mobile number is required"),
            Regexp(r"^[6-9]\d{9}$", message="Invalid mobile number")
        ]
    )

    password = PasswordField(
        "Password",
        validators=[
            DataRequired(message="Password is required")
        ]
    )