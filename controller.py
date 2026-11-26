from flask import render_template, request, redirect, url_for, session
from flask_login import login_required, login_user, logout_user, current_user
from main import app, db
from models import User


@app.route('/register/', methods=['GET', 'POST'])
def registration():
    """
    Блок регистрация аккаунта

    Подключаем шаблон с регистрацией и записываем полученные данные в базу данных
    Returns: возвращаем html шаблон
    """
    if request.method == 'POST':
        name = request.form.get('name')
        surname = request.form.get('surname')
        phone_number = request.form.get('phone_number')
        telegram = request.form.get('telegram')
        email = request.form.get('email')
        password = request.form.get('password')
        user = User(email=email, password=password, name=name, surname=surname,
                    phone_number=phone_number, telegram=telegram)
        if user:
            db.session.add(user)
            db.session.commit()
    return render_template('register.html')


@app.route('/login/', methods=['GET', 'POST'])
def login():
    """
    Блок входа в аккаунт

    Подключаем шаблон с авторизацией и проверяем полученные данные в базе данных,
    если данные верны, то вызываем функцию
    Returns: возвращаем html шаблон
    """
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')
        user = User.query.filter_by(email=email, password=password).first()
        if user:
            login_user(user)
            last_page = session.get('last_page')
            if last_page:
                print(last_page)
                return redirect(last_page)
            else:
                return redirect(url_for('profile'))
    return render_template('authorization.html')


@app.route('/profile/')
@login_required
def profile():
    return render_template('profile.html', user=current_user)


@app.route('/logout/')
@login_required
def logout():
    """
    Функция выхода из аккаунта

    Return: возвращает на страницу авторизации
    """
    logout_user()
    return redirect(url_for('login'))


@app.after_request
def redirect_to_sign(response):
    """
    Обработчик ошибки 401

    Return: если ошибка возникла, то перенаправляем на страницу авторизации, в
    ином случае вызываем функцию response
    """
    if response.status_code == 401:
        last_page = request.url
        session['last_page'] = last_page
        return redirect(url_for('login'))
    return response


# @app.route('/index/')
# def index():
#     # Сохраняем URL последней страницы в сессии
#     last_page = request.url
#     session['last_page'] = last_page
#     return 'Последняя страница: {}'.format(last_page)


@app.route('/user-page/')
def user_page():
    # Получаем URL из сессии и отображаем страницу
    last_page = session.get('last_page')
    if last_page:
        return last_page
    else:
        return 'Страница не найдена'


@app.route('/profile/<int:user_id>')
def other_profile(user_id):
    user = User.query.filter_by(id=user_id).first()
    return render_template('profile.html', user=user)


@app.route('/home/')
def home():
    return render_template('home.html')
