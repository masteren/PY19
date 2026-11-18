from sqlalchemy import create_engine, text, select, column, table

# engineの作成(DB接続の必要情報定義)
engine = create_engine(
    'sqlite:///1112_sqlalchemy/user.db', echo=True
    # 裏で動作しているSQLを出力する
)

# SQL Expression Language関数によるSQL生成が可能。
# サニタイジングは自動で施される。
query = (
    select(
        column('id'),
        column('name'),
        )
        .select_from(table('user'))
        .where(column('id') >= 2)
    )

# select
with engine.connect() as con:
    result = con.execute(query)

print(result.all())
