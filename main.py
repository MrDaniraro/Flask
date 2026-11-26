from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
import uuid
from flask_login import LoginManager

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
db = SQLAlchemy(app)
migrate = Migrate(app, db)
app.config['SECRET_KEY'] = str(uuid.uuid4())
manager = LoginManager(app)

if __name__ == '__main__':
    from controller import *
    from errors import *

    app.run(debug=True, port=5001)

# MVC - архитектурный шаблон
# M - Model (база данных - models.py)
# V - Views (директория templates)
# C - Controller (то, где находятся @app.route - controller.py)
# main.py - запуск проекта
# mail.py - взаимодействие с почтой
# errors.py - всё что связано с ошибками(обработка)
# business_logic.py - бизнес-логика вашего проекта. Может быть представлена 1
# файлом, или несколькими файлами с производным названием. Если файлов несколько,
# то их лучше вынести в отдельную директорию с названием business_logic или services.
# config.py - секретики
