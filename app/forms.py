from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SelectField, TextAreaField, SubmitField
from wtforms.validators import DataRequired, Email, EqualTo, Length, ValidationError
from app.models import User

class RegistrationForm(FlaskForm):
    """User registration form"""
    username = StringField('Username', 
                          validators=[DataRequired(), Length(min=3, max=80)])
    email = StringField('Email', 
                       validators=[DataRequired(), Email()])
    full_name = StringField('Full Name', 
                           validators=[DataRequired(), Length(min=2, max=120)])
    password = PasswordField('Password', 
                            validators=[DataRequired(), Length(min=6)])
    confirm_password = PasswordField('Confirm Password',
                                    validators=[DataRequired(), EqualTo('password')])
    user_type = SelectField('User Type',
                           choices=[('farmer', 'Farmer'), ('buyer', 'Buyer')],
                           validators=[DataRequired()])
    phone = StringField('Phone Number')
    location = StringField('City/Location')
    submit = SubmitField('Register')
    
    def validate_username(self, username):
        user = User.query.filter_by(username=username.data).first()
        if user:
            raise ValidationError('Username already exists. Please choose a different one.')
    
    def validate_email(self, email):
        user = User.query.filter_by(email=email.data).first()
        if user:
            raise ValidationError('Email already registered. Please use a different one.')


class LoginForm(FlaskForm):
    """User login form"""
    username = StringField('Username', 
                          validators=[DataRequired()])
    password = PasswordField('Password', 
                            validators=[DataRequired()])
    submit = SubmitField('Login')


class ProductForm(FlaskForm):
    """Product listing form"""
    name = StringField('Product Name', 
                      validators=[DataRequired(), Length(min=3, max=150)])
    description = TextAreaField('Description', 
                               validators=[Length(min=10, max=1000)])
    category = SelectField('Category',
                          choices=[
                              ('vegetables', 'Vegetables'),
                              ('fruits', 'Fruits'),
                              ('grains', 'Grains'),
                              ('dairy', 'Dairy'),
                              ('spices', 'Spices'),
                              ('other', 'Other')
                          ],
                          validators=[DataRequired()])
    crop_type = StringField('Crop Type')
    base_price = StringField('Price', 
                            validators=[DataRequired()])
    quantity = StringField('Quantity', 
                          validators=[DataRequired()])
    unit = SelectField('Unit',
                      choices=[
                          ('kg', 'Kilogram (kg)'),
                          ('liter', 'Liter (L)'),
                          ('pieces', 'Pieces'),
                          ('ton', 'Ton'),
                          ('bag', 'Bag'),
                          ('bunch', 'Bunch')
                      ],
                      validators=[DataRequired()])
    quality_grade = SelectField('Quality Grade',
                               choices=[
                                   ('premium', 'Premium'),
                                   ('standard', 'Standard'),
                                   ('economy', 'Economy')
                               ],
                               validators=[DataRequired()])
    submit = SubmitField('List Product')


class UpdatePriceForm(FlaskForm):
    """Update product price form"""
    current_price = StringField('New Price', 
                               validators=[DataRequired()])
    reason = StringField('Reason for Change')
    submit = SubmitField('Update Price')


class OrderForm(FlaskForm):
    """Place order form"""
    quantity = StringField('Quantity', 
                          validators=[DataRequired()])
    delivery_address = TextAreaField('Delivery Address',
                                    validators=[DataRequired(), Length(min=10)])
    notes = TextAreaField('Special Instructions')
    submit = SubmitField('Place Order')
