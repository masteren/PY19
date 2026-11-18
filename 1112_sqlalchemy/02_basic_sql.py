from sqlalchemy import create_engine, text

# engineの作成(DB接続の必要情報定義)
engine = create_engine(
    'sqlite:///1112_sqlalchemy/user.db', echo=True
    # 裏で動作しているSQLを出力する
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

# update
sql = text("UPDATE user SET name=:name WHERE id=:id")
with engine.connect() as con:
    # SQlの実行
    result = con.execute(sql,{'id':3, 'name':'c'})
    con.commit()

    print(f'更新件数:{result.rowcount}')

# delete
sql = text("DELETE from user WHERE name=:name")
with engine.connect() as con:
    # SQlの実行
    result = con.execute(sql,{'name':'b'})
    con.commit()

    print(f'削除件数:{result.rowcount}')
# select
sql = text("SELECT * from user")
with engine.connect() as con:
    # SQlの実行
    result = con.execute(sql)
    for row in result:
        print(f"id={row.id},name={row.name}")
    con.commit()

    # rowcountは更新系で、影響を受けた行数を返すため、抽出系では使えない。
    # print(f'件数:{result.rowcount}')
