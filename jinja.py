from flask import Flask,render_template,request,redirect,url_for
app = Flask(__name__)

@app.route("/")
def hello():
    return "<html><h1>Welcome to the flask course</h1></html>"

@app.route("/index",methods=['GET'] )
def index():
    return render_template('index.html')

@app.route("/about")
def about():
    return render_template('about.html')

@app.route("/form",methods=['GET','POST'])
def form():
    if request.method=='POST':
        name=request.form['name']
        return f'hello {name}!'
    return render_template('form.html')


#@app.route("/submit",methods=['GET','POST'])
#def submit():
#    if request.method=='POST':
#        name=request.form['name']
#        return f'hello {name}!'
#    return render_template('form.html')

#variable rule
@app.route("/success/<int:score>")
def success(score):
    res=""
    if score>=50:
        res="PASS"
    else:
        res="FAIL"

    return render_template('result.html',results=res)

@app.route("/successres/<int:score>")
def successres(score):
    res=""
    if score>=50:
        res="PASSED"
    else:
        res="FAILED"

    exp={'score':score,'res':res}    

    return render_template('result1.html',results=exp)

#if conditions
@app.route("/successif/<int:score>")
def successif(score):
    return render_template('result.html',results=score)

#variable rule
@app.route("/fail/<int:score>")
def fail(score):

    return render_template('result.html',results=score)

@app.route("/submit",methods=['POST','GET'])
def submit():
    total_score=0
    if request.method=='POST':
        science=float(request.form['science'])
        maths=float(request.form['maths'])
        c=float(request.form['c'])
        data_science=float(request.form['datascience'])

        total_score=(science+maths+c+data_science)/4
    else:
        return render_template('getresult.html')
    


    return redirect(url_for('successres',score=total_score))



if __name__ == "__main__":
    app.run(debug=True)
