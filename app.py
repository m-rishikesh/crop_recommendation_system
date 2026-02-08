from flask import Flask,request,render_template,flash
import predict
app = Flask(__name__)
app.secret_key = "super_secret_key_for_session"
@app.route("/",methods = ['GET','POST'])
def recommand():
    if request.method == 'POST':
        K = request.form.get('k')
        N = request.form.get('n')
        P = request.form.get('p')
        T = request.form.get('T')
        pH = request.form.get('pH')
        mm = request.form.get('mm')
        h = request.form.get('h')
        hec = request.form.get('hec')

        flash_message=predict.takeParam(N,P,K,T,h,pH,mm,hec)
        print(flash_message)
        flash(flash_message,"success")
    return render_template('index.html')
