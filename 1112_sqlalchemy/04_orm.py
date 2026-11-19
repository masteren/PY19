from sqlalchemy import create_engine, String
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, Session
from typing import Optional
# engineの作成(DB接続の必要情報定義)
engine = create_engine(
    'sqlite:///1112_sqlalchemy/user2.db', echo=True
    # 裏で動作しているSQLを出力する
)

# モデルの元クラスを作成
class Base(DeclarativeBase):
    pass

# Baseクラスを継承して、テーブル用のクラスを定義する。
class User(Base):
    # テーブル名の決定(省略可)
    __tablename__ = 'user'

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    name: Mapped[str] = mapped_column(String(20))
    age: Mapped[int]
    address: Mapped[Optional[str]]
    # optionalでnull許容

# memo:実際に実行されるCREATE文に AUTO INCREMENT の記載がないが、
# 問題はない。これは、SQLiteが、INTのPRIMARY KEYは自動的に
# AUTO INCREMENTの扱いになるという仕様による。
# なので、「, autoincrement=True」自体も不要だが、
# もし自動採番したくない場合には、これをFalseとする必要がある。

# テーブルの作成
Base.metadata.create_all(bind=engine)

# 登録
# with Session(engine) as session:
#     user = User(name='b', age=21, address='神奈川')
#     session.add(user)
#     session.commit()

# 抽出
with Session(engine) as session:
    # session.queryを使って、一行ずつ取得する
    for user in session.query(User):
        print(user.id, user.name, user.age, user.address)

# .all()付与で、全件一括リスト取得
    users = session.query(User).all()
    # webアプリでは、これをtemplateに受け渡す

    for user in users:
        print(user.id, user.name, user.age, user.address)
# .all()あり→全件一括取得＝スピード〇、メモリ×
#  →usersの形で、別のプログラムに受け渡すときに使う（ほぼこっち）。
# .all()なし→１行ずつ取得＝スピード×、メモリ〇
#　→データ量がものすごい多い（何千、何万の）ときに使う。
# ※別件、こっち(.all()なし)はsessionのwith文の中で用いる縛りがある。
# memo: 遅延closeや、クエリの遅延評価などで、with文の外でも動いてしまう
# ことがあるが、これはたまたまなのでNG。

# .firstで最初の1行のみ取得
    user = session.query(User).first()
    if user:
        print(user.id, user.name, user.age, user.address)
    # 0の場合NONEのため、ガチガチに組むならif user:といった
    # チェック処理が必要
