from sqlalchemy import create_engine, text

# engineの作成(DB接続の必要情報定義)
engine = create_engine(
    'sqlite:///1112_sqlalchemy/user.db', echo=True # 裏で動作しているSQLを出力する
)

# SQL文を定義する。
sql = text('''\
CREATE TABLE IF NOT EXISTS user(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name STRING
)\
''')

with engine.connect() as con:
    # SQlの実行
    con.execute(sql)
    con.commit()


# insert サニタイジング無し
# sql = text("INSERT INTO user(name) VALUES('Alice')")
# with engine.connect() as con:
#     # SQlの実行
#     result = con.execute(sql)
#     con.commit()

#     print(f'挿入件数:{result.rowcount}')

# insert サニタイジング有り
# sql = text("INSERT INTO user(name) VALUES(:name)")
# with engine.connect() as con:
#     # SQlの実行
#     result = con.execute(sql,{'name':'b'})
#     con.commit()

#     print(f'挿入件数:{result.rowcount}')
