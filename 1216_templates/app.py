from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def index():
    return  render_template('index.html')

@app.route('/component')
def component():
    return  render_template('component.html')

@app.route('/extends')
def extends():
    return  render_template('extends.html')

@app.route('/macro')
def macro():
    return  render_template('macro.html')

@app.route('/filter')
def filter():
    age = 20
    colors = ['r', 'g', 'b']

    return  render_template(
        'filter.html',
        age=age,
        colors=colors
        )

if __name__ == '__main__':
    app.run('0.0.0.0', 5005, debug= True)


