from sqlalchemy import create_engine

# engineの作成(DB接続の必要情報定義)
engine = create_engine(
    'sqlite:///1112_sqlalchemy/user.db', echo=True
    # 裏で動作しているSQLを出力する
)

