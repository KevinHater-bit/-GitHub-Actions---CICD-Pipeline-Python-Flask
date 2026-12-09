from flask import Flask, render_template_string

# static_folder="." позволяет брать картинки прямо из корня проекта
application = Flask(__name__)

CHARACTERS = [
    {
        "name": "Никита Сатюков",
        "file": "Isagi.jpg",
        "role": "Нападающий",
        "desc": "Главный герой. Читает поле на несколько шагов вперед и постоянно адаптируется. Вонючие ноги и потные яйца страшнее игрока на поле не найти"
    },
    {
        "name": "Виталий Черныш",
        "file": "Kunigami.jpg",
        "role": "Нападающий",
        "desc": "Обладает мощнейшим ударом с левой ноги и впечатляющей физической силой. Согнул калитку пытаясь её открыть пьяный и затоптал бабку в подьезде чтоб не втыкала"
    },
    {
        "name": "Одессит(хуй знает кто это)",
        "file": "Reo.jpg",
        "role": "Полузащитник",
        "desc": "Универсальный игрок, способный копировать приемы и стиль других футболистов. Я его встретил в роблоксе там его и оставил"
    },
    {
        "name": "Ярик",
        "file": "Sae.jpg",
        "role": "Полузащитник",
        "desc": "Признанный гений японского футбола с идеальным пасом и холодным расчетом. Это все что про него можно сказать"
    },
]

HTML_PAGE = """
<!doctype html>
<html lang="ru">
<head>
    <meta charset="utf-8">
    <title>Blue Lock — Flask</title>
    <style>
        body {
            font-family: sans-serif;
            background-color: #0f172a;
            color: #f8fafc;
            margin: 0;
            padding: 40px 20px;
            text-align: center;
        }
        h1 { color: #38bdf8; margin-bottom: 10px; }
        .subtitle { color: #94a3b8; margin-bottom: 40px; }
        .gallery {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
            gap: 24px;
            max-width: 1000px;
            margin: 0 auto;
        }
        .card {
            background: #1e293b;
            border: 1px solid #334155;
            border-radius: 14px;
            overflow: hidden;
            transition: transform 0.2s;
        }
        .card:hover { transform: translateY(-6px); border-color: #38bdf8; }
        .card img { width: 100%; height: 280px; object-fit: cover; display: block; }
        .card-body { padding: 16px; }
        .card-body h2 { font-size: 1.2rem; margin: 0 0 6px; }
        .role { color: #38bdf8; font-size: 0.9rem; font-weight: bold; margin: 0 0 10px; }
        .desc { color: #cbd5e1; font-size: 0.85rem; line-height: 1.4; margin: 0; }
    </style>
</head>
<body>
    <h1>Blue Lock Gallery</h1>
    <p class="subtitle">Лучшие игроки проекта на Python + Flask</p>

    <div class="gallery">
        {% for char in characters %}
        <div class="card">
            <img src="/static/{{ char.file }}" alt="{{ char.name }}">
            <div class="card-body">
                <h2>{{ char.name }}</h2>
                <p class="role">{{ char.role }}</p>
                <p class="desc">{{ char.desc }}</p>
            </div>
        </div>
        {% endfor %}
    </div>
</body>
</html>
"""

@application.route("/")
def index():
    return render_template_string(HTML_PAGE, characters=CHARACTERS)

if __name__ == "__main__":
    application.run(debug=True)