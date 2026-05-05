
from flask import Flask, render_template, request, redirect
from flask_sqlalchemy import SQLAlchemy
app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///data.db'
db = SQLAlchemy(app)
class User(db.Model):
id = db.Column(db.Integer, primary_key=True)
name = db.Column(db.String(100))
email = db.Column(db.String(100))
@app.route('/')
def home():
users = User.query.all()
return render_template('index.html', users=users)
@app.route('/add', methods=['POST'])
def add():
name = request.form['name']
email = request.form['email']
user = User(name=name, email=email)
db.session.add(user)
db.session.commit()
return redirect('/')
@app.route('/delete/<int:id>')
def delete(id):
user = User.query.get(id)
db.session.delete(user)
db.session.commit()
return redirect('/')
@app.route('/update/<int:id>', methods=['GET', 'POST'])

11

def update(id):
user = User.query.get(id)
if request.method == 'POST':
user.name = request.form['name']
user.email = request.form['email']
db.session.commit()
return redirect('/')
return render_template('update.html', user=user)
if __name__ == "__main__":
with app.app_context():
db.create_all()
app.run(debug=True, port=5001)