from flask import Flask, render_template, request

app = Flask(__name__, template_folder='Templates')

@app.route('/')
def index():
    return render_template('login.html')

@app.route('/login', methods=['POST'])
def login():
    nama = request.form['nm']
    return 'Welcome %s' % nama

if __name__ == '__main__':
    app.run(debug=True)

