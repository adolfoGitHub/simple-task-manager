from flask import Blueprint, redirect, url_for, session, flash, current_app
from flask_login import login_user, logout_user, login_required
from werkzeug.security import generate_password_hash
from app.models import User
from app import db, login_manager
from app import create_app
from flask_oauthlib.client import OAuth
import os

auth = Blueprint('auth', __name__)
oauth = OAuth()

# Configure Google OAuth
google = oauth.remote_app(
    'google',
    consumer_key='GOOGLE_CLIENT_ID',
    consumer_secret='GOOGLE_CLIENT_SECRET',
    request_token_params={
        'scope': 'email profile'
    },
    base_url='https://www.googleapis.com/oauth2/v1/',
    request_token_url=None,
    access_token_method='POST',
    access_token_url='https://accounts.google.com/o/oauth2/token',
    authorize_url='https://accounts.google.com/o/oauth2/auth',
)

@auth.route('/login')
def login():
    callback_url = url_for('auth.authorized', _external=True)
    return google.authorize(callback=callback_url)

@auth.route('/logout')
@login_required
def logout():
    logout_user()
    session.clear()
    flash('You have been logged out.', 'info')
    return redirect(url_for('main.index'))

@auth.route('/login/authorized')
def authorized():
    resp = google.authorized_response()
    if resp is None or resp.get('access_token') is None:
        return 'Access denied: reason={} error={}'.format(
            request.args['error_reason'],
            request.args['error_description']
        )

    # Fetch user info from Google
    session['google_token'] = (resp['access_token'], '')
    user_info = google.get('userinfo')

    # Create or update user in database
    user = User.query.filter_by(email=user_info.data['email']).first()
    if not user:
        user = User(
            email=user_info.data['email'],
            name=user_info.data['name']
        )
        db.session.add(user)
        db.session.commit()

    # Log in the user
    login_user(user)
    flash('Successfully logged in!', 'success')
    return redirect(url_for('main.index'))

@google.tokengetter
def get_google_oauth_token():
    return session.get('google_token')
