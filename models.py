from datetime import datetime
from flask_login import UserMixin

from main import db, app, manager


class Base(db.Model):
    """
    Создание базы данных
    """
    __abstract__ = True
    id = db.Column(db.Integer, primary_key=True)


class User(Base, db.Model, UserMixin):
    """
    Создание таблицы в базе данных
    """
    name = db.Column(db.String(20), nullable=False)
    surname = db.Column(db.String(20), nullable=False)
    phone_number = db.Column(db.String(30), nullable=False)
    telegram = db.Column(db.String(40), nullable=False)
    email = db.Column(db.String(48), unique=True, nullable=False)
    password = db.Column(db.String(64), nullable=False)
    created_at = db.Column(db.DateTime, nullable=False, default=datetime.today)


with app.app_context():
    """
    Сохранение всех изменений в базу данных 
    """
    db.create_all()


@manager.user_loader
def load_user(user_id):
    """
    Функция чтения данных в базе данных с id ключом

    Return: возвращает полученные данные о пользователе
    """
    return User.query.get(user_id)
