import sqlalchemy as sa
from flask_login import current_user
from flask_wtf import FlaskForm
from wtforms import BooleanField, PasswordField, StringField, SubmitField, TextAreaField
from wtforms.validators import DataRequired, Length, ValidationError

from app import db
from app.models import User


class LoginForm(FlaskForm):
    username = StringField("Username", validators=[DataRequired()])
    password = PasswordField("Password", validators=[DataRequired()])
    remember_me = BooleanField("Remember me")
    submit = SubmitField("Log in")


class PostForm(FlaskForm):
    body = TextAreaField("Say something", validators=[DataRequired(), Length(max=140)])
    submit = SubmitField("Post")


class EditProfileForm(FlaskForm):
    username = StringField("Username", validators=[DataRequired(), Length(max=64)])
    about_me = TextAreaField("About me", validators=[Length(max=140)])
    submit = SubmitField("Save")

    def validate_username(self, field):
        # Your own name is taken too, by you: that one is fine.
        query = sa.select(User).where(User.username == field.data, User.id != current_user.id)
        if db.session.scalar(query):
            raise ValidationError("Please use a different username.")
