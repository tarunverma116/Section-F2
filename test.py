from flask import Flask , render_template
from list_students import get_students
app = Flask(__name__)

@app.route("/")
def students():
                return  "Welcome To GLA University"

@app.route("/flask")
def flask_fun():
		return "Welcome to flask"

@app.route("/sec")
def section():
		return "Section F"

@app.route("/html")
def test_html():
		list_of_students = get_students()
		return render_template("test.html" , los =list_of_students)



if __name__ == "__main__":
		app.run(debug=True) 

