# Student Card Lab

Навчальний веб-додаток на FastAPI для лабораторної роботи. Проєкт реалізує сайт-візитку студента, окрему сторінку з розширеною інформацією та POST-форму побажання з валідацією даних.

## Функціональність

- головна сторінка-візитка студента;
- сторінка `about` з навчальними цілями, навичками та хобі;
- HTML-форма побажання студенту з методом `POST`;
- передача даних із Python у Jinja2-шаблони;
- валідація форми через Pydantic;
- підключені статичні файли, favicon та базовий CSS;
- автоматична документація Swagger/OpenAPI: `/docs`.

## Структура проєкту

```text
lab1/
├─ .python-version
├─ .venv/
├─ app/
│  ├─ __init__.py
│  ├─ main.py
│  ├─ routes/
│  │  ├─ __init__.py
│  │  └─ pages.py
│  ├─ schemas/
│  │  ├─ __init__.py
│  │  └─ wish.py
│  ├─ static/
│  │  ├─ favicon.svg
│  │  └─ css/
│  │     └─ styles.css
│  └─ templates/
│     ├─ about.html
│     ├─ base.html
│     ├─ error.html
│     ├─ index.html
│     ├─ wish_form.html
│     └─ wish_result.html
├─ pyproject.toml
├─ README.md
├─ REPORT_TEXT.md
└─ uv.lock
```

## Команди тільки через uv

### 1. Створення проєкту

```powershell
uv init --app --no-package --name student-business-card --description "Навчальний FastAPI веб-додаток для лабораторної роботи" --vcs none .
```

### 2. Створення віртуального середовища

```powershell
uv venv .venv
```

### 3. Додавання залежностей

```powershell
uv add fastapi jinja2 python-multipart "uvicorn[standard]"
```

### 4. Запуск застосунку

```powershell
uv run uvicorn app.main:app --reload
```

Після запуску веб-додаток буде доступний за адресою `http://127.0.0.1:8000`, а Swagger UI за адресою `http://127.0.0.1:8000/docs`.

## Як працює проєкт

- `app/main.py` створює екземпляр `FastAPI`, підключає статичні файли, шаблони та глобальні обробники помилок.
- `app/routes/pages.py` містить маршрути сторінок, передає дані в шаблони та обробляє `POST`-форму.
- `app/schemas/wish.py` виконує валідацію полів форми через Pydantic.
- `app/templates/` містить HTML-шаблони Jinja2 для всіх сторінок.
- `app/static/css/styles.css` відповідає за оформлення інтерфейсу.
- `app/static/favicon.svg` додає простий favicon.

## Швидка перевірка

1. Переконайтеся, що встановлено `uv`.
2. Створіть `.venv` та встановіть залежності командами вище.
3. Запустіть сервер: `uv run uvicorn app.main:app --reload`.
4. Відкрийте головну сторінку, сторінку `about`, форму `wishes` та перевірте `POST`-надсилання.
