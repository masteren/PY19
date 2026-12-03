from typing import Optional

from sqlalchemy import (
    create_engine,
    String,
    select,
    func,
    or_,
    asc,
    desc,
    update,
    delete,
)
from sqlalchemy.orm import DeclarativeBase, Mapped, Session, mapped_column

# engineの作成(DB接続の必要情報定義)
engine = create_engine(
    'sqlite:///1125/user3.db',
    echo=True
)


# モデルの元クラスを作成
class Base(DeclarativeBase):
    pass


# Baseクラスを継承して、テーブル用のクラスを定義する。
class User(Base):
    __tablename__ = 'user'

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    name: Mapped[str] = mapped_column(String(20))
    age: Mapped[int]
    address: Mapped[Optional[str]]  # Optionalでnull許容（defaultはNOT NULL）


# テーブルの生成
Base.metadata.create_all(engine)

# 登録
# with Session(engine) as session:
#     user = User(name='c', age=0, address='大阪')
#     session.add(user)
#     session.commit()

# 取得
with Session(engine) as session:
    # select() でステートメント(SQL文)≒クエリを組み立て、
    # session.scalars() で実行する（ORMオブジェクトを1つずつ返す）。
    # ※厳密にはqueryはselect文の意味合いが強く、
    # statementは、登録、更新、削除、抽出の全ての作成されたSQL文を指す。
    # ※scalarsはscalarの複数系なので、複数列を返す。

    # session.scalars(stmt) をそのままforで回すと、1行ずつ取得する。
    stmt = select(User)
    # for user in session.scalars(stmt):
    #     print(user.id, user.name, user.age, user.address)

    # .all()付与で、全件取得
    users = session.scalars(stmt).all()
    # Webアプリでは、これをTemplateに受け渡す。

    # for user in users:
    #     print(user.id, user.name, user.age, user.address)

    # .all()あり→全件一括取得＝スピード〇、メモリ×
    #  →usersの形で、別のプログラムに受け渡すときに使う（ほぼこっち）。
    # .all()なし→１行ずつ取得＝スピード×、メモリ〇
    #  →データ量がものすごい多い（何千、何万の）ときに使う。
    # ※別件、こっち(.all()なし)はsessionのwith文の中で用いる縛りがある。

    # .first()で、最初の１行のみ取得（なければNone）
    # stmtでワンクッション置かず、直書きもOK.
    user = session.scalars(select(User)).first()
    # if user is not None: # PEP8 では、Noneを明示的に判定する場合は、このisによる明記が推奨されている。
    #     print(user.id, user.name, user.age, user.address)
    # 0件の場合Noneのため、がちがちに組むならif user:といった
    # チェック処理が必要

    # session.scalar() で、スカラー(単一)値取得
    # SELECT COUNT(id) FROM user
    count = session.scalar(select(func.count(User.id)))
    print(count)

    # count(*)は、func.count()の引数なしで
    count = session.scalar(select(func.count()).select_from(User))
    print(count)

    # .limit()で取得件数絞り込み
    users = session.scalars(select(User).limit(2)).all()
    for user in users:
        print(user.id, user.name, user.age, user.address)

    # .limit().offset()で途中＆取得件数絞り込み
    users = session.scalars(select(User).limit(10).offset(2)).all()
    for user in users:
        print(user.id, user.name, user.age, user.address)

    # 列指定取得（複数列はORMオブジェクトではなくRowが返るので session.execute() を使う）
    # SELECT id, name FROM user
    rows = session.execute(select(User.id, User.name)).all()
    for row in rows:
        print(row.id, row.name)

    # .where()で絞り込み
    users = session.scalars(select(User).where(User.address == '東京')).all()
    for user in users:
        print(user.id, user.name, user.age, user.address)


    # andは.where()の中でカンマ区切りの列挙指定か、.where()の連続
    users = session.scalars(select(User).where(User.address == '東京', 21 <= User.age)).all()
    for user in users:
        print(user.id, user.name, user.age, user.address)

    # or_()でor()
    users = session.scalars(select(User).where(or_(User.id == 1, User.id == 3, User.id == 10))).all()
    for user in users:
        print(user.id, user.name, user.age, user.address)

    # or_()でin
    ids = [2, 3, 10]
    users = session.scalars(select(User).where(User.id.in_(ids))).all()
    for user in users:
        print(user.id, user.name, user.age, user.address)

    print("-------------------")
    # .lik()であいまい検索
    # where address like '%京%'
    users = session.scalars(select(User).where(User.address.like("%京%"))).all()
    for user in users:
        print(user.id, user.name, user.age, user.address)

    # .group_by()でグルーピング
    stmt = (  # この小括弧で、複数行に分けて書ける
        select(
            User.address,
            func.count().label('count'),
        )
        .group_by(User.address)
        .having()
    )
    rows = session.execute(stmt).all()
    for row in rows:
        print(row.address, row.count)
    print("-------------------")

    # orderby_by()で並び替え。ASC(昇順)/DESC(降順)省略時はASC
    users = session.scalars(select(User).order_by(User.id)).all()
    for user in users:
        print(user.id, user.name, user.age, user.address)

    # where + order_by
    users = session.scalars(select(User).where(User.id.in_(ids)).order_by(desc(User.id))).all()
    for user in users:
        print(user.id, user.name, user.age, user.address)

# order_by キー複数指定は .order_by()の中でカンマ区切り列挙指定か、.order_by()の連続
    users = session.scalars(select(User).order_by(User.address).order_by(desc(User.id))).all()
    for user in users:
        print(user.id, user.name, user.age, user.address)

    # 更新
    with Session(engine) as session:
        # 主キー指定での絞り込みによる更新は、session.getが便利
        user = session.get(User, 3)
        if user:
            user.address = '千葉'
            session.commit()

    # 複数行を一括更新したい場合はupdate()を使う
    result = session.execute(update(User).values(name= 'c', address='埼玉').where(22 <= User.age))
    session.commit()

    print(result.rowcount)# type: ignore

    # おまけ　ほとんどやらいない
    # .session.scalarsで得た複数オブジェクトに対する更新処理も可能。下の削除も同様。

    # 削除
    with Session(engine) as session:
        # session.getを用いて削除する
        user = session.get(User, 5)
        if user:
            session.delete(user)
            session.commit()

    # 複数行を一括削除したい場合はdelete()を使う
    result = session.execute(delete(User).where(or_(User.id == 7, User.id == 8)))
    session.commit()

    print(result.rowcount)# type: ignore
