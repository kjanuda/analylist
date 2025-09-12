from flask import Flask, render_template,request, redirect
#from helper import preprocessing, vectorizer, get_prediction


app = Flask(__name__)



data = dict()
reviews = []
positive = 0
negative = 0

@app.route("/")
def index():
    data['reviews'] = reviews
    data['positive'] = positive
    data['negative'] = negative

    

    return render_template('index.html', data=data)


if __name__ == "__main__":
    app.run()