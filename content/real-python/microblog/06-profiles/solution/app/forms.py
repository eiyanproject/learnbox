from flask_wtf import FlaskForm
from wtforms import BooleanField, PasswordField, StringField, SubmitField, TextAreaField
from wtforms.validators import DataRequired, Length


class LoginForm(FlaskForm):
    username = StringField("Username", validators=[DataRequired()])
    password = PasswordField("Password", validators=[DataRequired()])
    remember_me = BooleanField("Remember me")
    submit = SubmitField("Log in")


class EditProfileForm(FlaskForm):
    username = StringField("Username", validators=[DataRequired(), Length(max=64)])
    about_me = TextAreaField("About me", validators=[Length(max=140)])
    submit = SubmitField("Save")
