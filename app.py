from flask import Flask, render_template, url_for, request, redirect, flash, session
from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField, TextAreaField, PasswordField
from wtforms.validators import DataRequired, Email
from flask_sqlalchemy import SQLAlchemy
from flask_bcrypt import Bcrypt
import os
import secrets
from datetime import date
from dotenv import load_dotenv
import content


class ContactForm(FlaskForm):
    name = StringField('Name', validators=[DataRequired()])
    email = StringField('Email', validators=[Email()])
    message = TextAreaField('Message', validators=[DataRequired()])
    submit = SubmitField("Submit")

class LoginForm(FlaskForm):
    username = StringField('Username', validators=[DataRequired()])
    password = PasswordField('Password', validators=[DataRequired()])
    submit = SubmitField('Login')

load_dotenv()
app = Flask(__name__)

# These values were once public in this repo, so they are never accepted.
def private_env(name, public_value):
    value = os.getenv(name)
    return None if value == public_value else value

# Without a private key, use a random one: sessions then end whenever the app restarts.
app.secret_key = private_env('FLASK_SECRET_KEY', 'dontbelikethat') or secrets.token_hex(32)

app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DATABASE_URI', 'sqlite:///user-message.db')

db = SQLAlchemy(app)
bcrypt = Bcrypt(app)

class Message(db.Model):
    __tablename__ = "messages"
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(250))
    email = db.Column(db.String(250))
    message = db.Column(db.String(1000))


with app.app_context():
    db.create_all()
# Admin credentials. Admin login is disabled until both are set in the environment.
ADMIN_USERNAME = os.getenv('ADMIN_USERNAME')
ADMIN_PASSWORD = private_env('ADMIN_PASSWORD', 'admin')
ADMIN_ENABLED = bool(ADMIN_USERNAME and ADMIN_PASSWORD)
ADMIN_PASSWORD_HASH = bcrypt.generate_password_hash(ADMIN_PASSWORD).decode('utf-8') if ADMIN_ENABLED else None
if not ADMIN_ENABLED:
    app.logger.warning('Admin login is disabled: set ADMIN_USERNAME and a private ADMIN_PASSWORD.')


@app.context_processor
def inject_profile():
    # Shared by every page: one place for name, email and links.
    # asset_version changes with the CSS and JS, so browsers don't reuse stale cached copies.
    asset_version = int(max(os.path.getmtime(os.path.join(app.static_folder, f)) for f in ("css/site.css", "js/site.js")))
    return {"profile": content.PROFILE, "current_year": date.today().year, "asset_version": asset_version}


@app.route('/')
def home():
    return render_template(
        'index.html',
        publications=content.PUBLICATIONS,
        experience=content.EXPERIENCE,
        featured_projects=content.FEATURED_PROJECTS,
        other_projects=content.OTHER_PROJECTS,
        education=content.EDUCATION,
        certifications=content.CERTIFICATIONS,
        skills=content.SKILLS,
    )

@app.route('/contactme', methods=['GET', 'POST'])
def contact_page():
    contact_form = ContactForm()
    if request.method == "POST" and contact_form.validate_on_submit():
        name = contact_form.name.data
        email = contact_form.email.data
        message = contact_form.message.data

        new_message = Message(name=name, email=email, message=message)
        db.session.add(new_message)
        db.session.commit()
        flash("Thanks for your message. I'll get back to you soon.", 'success')
        return redirect(url_for('contact_page'))
    return render_template('contact.html', form=contact_form)

@app.route('/login', methods=['GET', 'POST'])
def login():
    form = LoginForm()
    if form.validate_on_submit():
        username = form.username.data
        password = form.password.data
        if ADMIN_ENABLED and username == ADMIN_USERNAME and bcrypt.check_password_hash(ADMIN_PASSWORD_HASH, password):
            session['admin_logged_in'] = True
            return redirect(url_for('admin_page'))
        else:
            flash('Login Unsuccessful. Please check username and password', 'danger')
    return render_template('login.html', form=form)

@app.route('/admin', methods=['GET'])
def admin_page():
    if not session.get('admin_logged_in'):
        return redirect(url_for('login'))
    messages = Message.query.all()
    return render_template('admin.html', messages=messages)

@app.route('/delete_message/<int:message_id>', methods=['POST'])
def delete_message(message_id):
    if not session.get('admin_logged_in'):
        return redirect(url_for('login'))
    message = Message.query.get(message_id)
    if message:
        db.session.delete(message)
        db.session.commit()
        flash('Message deleted successfully', 'success')
    else:
        flash('Message not found', 'error')
    return redirect(url_for('admin_page'))

@app.route('/logout')
def logout():
    session.pop('admin_logged_in', None)
    return redirect(url_for('login'))


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5001))
    app.run(debug=True, port=port)
