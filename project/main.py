#Импорт
from flask import Flask, render_template, request


app = Flask(__name__)

#Первая страница
@app.route('/')
def index():
    return render_template('index.html')


@app.route('/<size>')
def lights(size):
    return render_template(
                            'info.html', 
                            size=size
                           )


app.run(debug=True)