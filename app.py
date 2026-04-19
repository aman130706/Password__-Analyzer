import re
from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    message = ""
    
    if request.method == 'POST':
        email = request.form.get('email', '')
        mobile = request.form.get('mobile', '')
        password = request.form.get('password', '')
        confirm = request.form.get('confirm', '')

        # Validation Regex Patterns
        email_pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        mobile_pattern = r'^[6-9]\d{9}$'
        password_pattern = r'^(?=.*[A-Z])(?=.*[a-z])(?=.*\d)(?=.*[@$!%*?&]).{8,}$'

        # Validation checks
        if not re.match(email_pattern, email):
            message = "Invalid email format ❌"
        elif not re.match(mobile_pattern, mobile):
            message = "Invalid mobile number. Must be 10 digits starting with 6-9 ❌"
        elif not re.match(password_pattern, password):
            # The password failed the main pattern, determine the specific reason:
            if len(password) < 8:
                message = "Password must be at least 8 characters long ❌"
            elif not re.search(r'[A-Z]', password):
                message = "Password must contain at least one uppercase letter ❌"
            elif not re.search(r'[a-z]', password):
                message = "Password must contain at least one lowercase letter ❌"
            elif not re.search(r'\d', password):
                message = "Password must contain at least one numeric digit ❌"
            elif not re.search(r'[@$!%*?&]', password):
                message = "Password must contain at least one special character (@$!%*?&) ❌"
            else:
                message = "Password does not meet requirements ❌"
        elif password != confirm:
            message = "Passwords do not match ❌"
        else:
            message = "Account created successfully ✅"

    return render_template('index.html', message=message)

if __name__ == '__main__':
    app.run(debug=True)