from flask import Flask, render_template, request, redirect, url_for, session
import random

app = Flask(__name__)
app.secret_key = "replace-with-a-secure-key"

@app.route('/')
def index():
    # Ensure a target number exists in the session
    if 'target' not in session:
        session['target'] = random.randint(1, 100)
        session['guesses'] = 0
    return render_template('index.html', guesses=session.get('guesses', 0))

@app.route('/guess', methods=['POST'])
def guess():
    try:
        user_guess = int(request.form.get('guess', 0))
    except ValueError:
        user_guess = None
    target = session.get('target')
    session['guesses'] = session.get('guesses', 0) + 1
    if user_guess is None:
        message = "Please enter a valid number."
    elif user_guess < target:
        message = "Too low!"
    elif user_guess > target:
        message = "Too high!"
    else:
        message = f"Correct! The number was {target}. You guessed it in {session['guesses']} tries."
        # Reset for a new game
        session.pop('target', None)
        session.pop('guesses', None)
    return render_template('index.html', message=message, guesses=session.get('guesses', 0))

if __name__ == '__main__':
    # Run on localhost for development; in production use a WSGI server.
    app.run(host='0.0.0.0', port=5000, debug=True)
