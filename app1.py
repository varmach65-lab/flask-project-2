from flask import Flask
app = Flask(__name__)
@app.route('/course/<string:name>')     #/course/java
def Course(name):
    return f"my course name is {name}"

#example of int
@app.route('/add/<int:a>/<int:b>') 
def Addition(a,b):
    return f"the addition of {a} and {b} is {a+b}"

@app.route('/num/<int:a>')
def Number(a):
    return f"my number is {a}"


#example of float
@app.route('/half/<float:num>')
def Half(num):
    return f"half of {num} is {num/2}"

#example of path
@app.route('/imgpath/<path:p>')
def ImagePath(p):
    return f"the image path is {p}"

#example for uuid:8-4-4-4-12
@app.route('/obj/<uuid:o>')
def Object(o):
    return f"the uuid string is  {o}"

if __name__ == '__main__':
    app.run(debug=True)