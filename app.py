from flask import Flask, render_template, request  # Flask — веб-фреймворк, render_template — для рендерингу HTML, request — для отримання даних з форм
import os  # Для роботи з файловою системою та поточною директорією
 

def index():
    # Передаємо дані в HTML-шаблон
    return render_template("index.html")


    # Запускаємо Flask-додаток на 0.0.0.0 (доступ з усіх IP)
app = Flask(__name__, template_folder=os.getcwd(), static_folder=os.getcwd())
app.add_url_rule("/","index",index)
port = int(os.environ.get('PORT', 5000))  # Можна змінити через змінну середовища PORT
app.run(host="0.0.0.0", port=port, debug=False)
