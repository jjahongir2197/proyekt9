from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime, timedelta

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///library.db'
db = SQLAlchemy(app)

class Member(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))

class Book(db.Model):
    id = db.Column(db.Integer, primary_key=True)

    title = db.Column(db.String(200))
    author = db.Column(db.String(100))
    available = db.Column(db.Boolean, default=True)

class Borrow(db.Model):
    id = db.Column(db.Integer, primary_key=True)

    member_id = db.Column(db.Integer)
    book_id = db.Column(db.Integer)

    borrow_date = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )

    return_date = db.Column(db.DateTime)

def borrow_book(member_id, book_id):
    book = Book.query.get(book_id)

    if not book.available:
        return "Book unavailable"

    book.available = False

    borrow = Borrow(
        member_id=member_id,
        book_id=book_id,
        return_date=datetime.utcnow() + timedelta(days=7)
    )

    db.session.add(borrow)
    db.session.commit()

    return "Book borrowed"

with app.app_context():
    db.create_all()

    b1 = Book(title="Python", author="Guido")
    db.session.add(b1)
    db.session.commit()

    print(borrow_book(1, 1))
