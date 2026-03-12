from flask_wtf import FlaskForm
from wtforms import StringField , PasswordField , SubmitField
from wtforms.validators import DataRequired, Length, Email
class RegisterForm(FlaskForm):
    username = StringField('Username', validators = [DataRequired() , Length(min =4 , max=25)])
    mobile = StringField('Mobile' , validators = [DataRequired("Mobile number is required"), Length(min=10,max=15) ])
    email = StringField('Email' , validators = [DataRequired("Email is required"), Email()])
    password = PasswordField('Password',validators=[DataRequired("Password is required"), Length(min=8, max=20)])
    submit = SubmitField("Register")
    