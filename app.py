import re
from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    message = ""
    
    if request.method == 'POST':
        password = request.form.get('password', '')
        confirm = request.form.get('confirm', '')

        # Enhanced specific validation checks
        if len(password) != 8:
            message = "Password must be exactly 8 characters long ❌"
        elif not re.search(r'[A-Z]', password):
            message = "Password must contain at least one uppercase letter ❌"
        elif not re.search(r'[a-z]', password):
            message = "Password must contain at least one lowercase letter ❌"
        elif not re.search(r'\d', password):
            message = "Password must contain at least one numeric digit ❌"
        elif not re.search(r'[@$!%*?&]', password):
            message = "Password must contain at least one special character (@$!%*?&) ❌"
        elif password != confirm:
            message = "Passwords do not match ❌"
        else:
            message = "Strong Password ✅"

    return render_template('index.html', message=message)

if __name__ == '__main__':
    app.run(debug=True)