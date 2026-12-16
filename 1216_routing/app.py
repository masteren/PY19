from flask import Flask

app = Flask(__name__)

@app.route('/data/<id>')
def a(id):
    return  id

@app.route('/data/<id>/<name>')
def b(id, name):
    return  id + name

@app.route('/conv/<int:id>')
def conv(id):
    return  str(id + 1)

if __name__ == '__main__':
    app.run('0.0.0.0', 5005, debug= True)

# 戻り値はstrである必要がある。
# 型が違うとNot Foundになる。

#[型一覧]
# string:スラッシュなしのテキスト
# int:正の整数
# float:正の浮動小数点
# path:スラッシュ付きのテキスト
# uuid:UUID
