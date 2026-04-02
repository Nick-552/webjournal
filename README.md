# WebJournal

Учебный веб-сервис для ведения списков посещаемости и успеваемости студентов.

## Возможности

- авторизация преподавателя;
- справочник групп, студентов, дисциплин и занятий;
- фиксация посещаемости;
- выставление оценок;
- REST API для загрузки данных на клиентскую часть;
- современный интерфейс с межстраничной навигацией.

## Стек

- Python 3.12
- Django 5
- PostgreSQL
- TypeScript
- HTML/CSS

## Структура

```text
webjournal/
├── journal/
│   ├── static/journal/src/app.ts
│   ├── static/journal/app.js
│   ├── templates/journal/
│   ├── models.py
│   ├── views.py
│   ├── services.py
│   └── urls.py
├── webjournal/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── requirements.txt
└── manage.py
```
