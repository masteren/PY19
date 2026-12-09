# テーブル結合検証
from typing import List

from sqlalchemy import ForeignKey, String, create_engine, delete, event, select
from sqlalchemy.engine import Engine
from sqlalchemy.orm import (
    DeclarativeBase,
    Mapped,
    Session,
    joinedload,
    mapped_column,
    relationship,
    selectinload,
)


# 外部キー制約を有効にするためのコード
@event.listens_for(Engine, "connect")
def set_sqlite_pragma(dbapi_connection, connection_record):
    cursor = dbapi_connection.cursor()
    cursor.execute("PRAGMA foreign_keys=ON")
    cursor.close()
# SQLiteでは、外部キー制約が既定でOFFとなっている。


# engineの作成(DB接続の必要情報定義)
engine = create_engine(
    'sqlite:///1209/shop.db',
    echo=True
)


# モデルの元クラスを作成
class Base(DeclarativeBase):
    pass


# Baseクラスを継承して、テーブル用のクラスを定義する。
class User(Base):
    __tablename__ = 'user'

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(20))

    # リレーションシップの定義
    # ユーザーが複数の注文を持つ「一対多」の関係を定義

    orders: Mapped[List['Order']] = relationship(back_populates= 'user')

class Order(Base):
    __tablename__ = 'order'

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey('user.id'))
    amount: Mapped[int]

    # リレーションシップの定義
    user: Mapped['User'] = relationship(back_populates= 'orders')

#relationship
# 外部キーの定義だけでなく、双方での関係(relationship&back_populates)を設定することにより、
# よりコードが簡潔に書けるようになるため、SQL Alchemy 2系としての推奨事項となっている。
# これにより、user.ordersやorder.userといった取得が行えるようになる。


# テーブルの生成
Base.metadata.create_all(engine)

# ユーザー登録
with Session(engine) as session :
    users = [ User(name=name)  for name in ['a', 'b', 'c']]
    # session.add_all(users)
    # session.commit()
