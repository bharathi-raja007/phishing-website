import json
from pathlib import Path
from flask import Flask, render_template, request
from prediction import predict

app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH']=32768
data=json.loads(Path(__file__).with_name('model.json').read_text())

@app.after_request
def privacy(response):
    response.headers['Cache-Control']='no-store'
    response.headers['Content-Security-Policy']="default-src 'self'; form-action 'self'; frame-ancestors 'none'; base-uri 'none'"
    return response

@app.route('/',methods=['GET','POST'])
def index():
    result=error=None
    if request.method=='POST':
        try:
            result=predict(data['model'],request.form.get('url',''))
        except ValueError:
            error='Enter a valid domain or HTTP(S) address, such as example.org.'
    return render_template('index.html',result=result,error=error,r=data['report']), 400 if error else 200

if __name__=='__main__':
    app.run(host='127.0.0.1',port=5000,debug=False)
