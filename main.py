from flask import Flask,render_template,request


app = Flask(__name__)
@app.route('/')
def hello_world():
    return render_template('index.html')


@app.route('/success',methods=['POST'])
def success():
    if request.method == 'POST':
        fname = request.form['fname']
        lname = request.form['lname']
        city = request.form['city']
        phone = request.form['phone']
    return render_template('success.html',fname=fname,lname=lname,city=city,phone=phone)


if __name__ == '__main__':
    app.run(debug=True)