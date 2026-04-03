from app import db
from datetime import datetime
from werkzeug.security import generate_password_hash, check_password_hash
from sqlalchemy import event, text
from sqlalchemy.orm import object_session

class UserModel(db.Model):
    __tablename__ = 'users'

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    password_hash = db.Column(db.String(200), nullable=False)
    role = db.Column(db.String(20), nullable=False, default='cashier') # kasir atau admin
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)
    
class MemberModel(db.Model):
    __tablename__ = 'members'

    id = db.Column(db.Integer, primary_key=True)
    nama = db.Column(db.String(100), nullable=False)
    member_id = db.Column(db.String(50), unique=True, nullable=False)
    poin = db.Column(db.Integer, default=0)

    #relasi ke transaksi
    transactions = db.relationship('TransactionModel', backref='member', lazy=True)

class TransactionModel(db.Model):
    __tablename__ = 'transactions'

    id = db.Column(db.Integer, primary_key=True)
    total_belanja = db.Column(db.Float, nullable=False)
    tanggal = db.Column(db.DateTime, default=datetime.utcnow)
    member_id = db.Column(db.Integer, db.ForeignKey('members.id'))

#listener (otomatis poin)
@event.listens_for(TransactionModel, 'after_insert')
def update_member_points(mapper, connection, target):
    # hitung poin
    poin_earned = int(target.total_belanja // 10000)

    if poin_earned > 0:
       # pake raw SQL biar langsung update tanpa load objek member ke memory
       query = text("UPDATE members SET poin = poin + :p WHERE id = :mid")
       connection.execute(query, {"p": poin_earned, "mid": target.member_id})

