# Event Manager – Система организации корпоративных мероприятий

Система организации корпоративных мероприятий на Python с веб-интерфейсом на Django.

## 1. Назначение проекта

Event Manager – учебное приложение для учёта корпоративных мероприятий (тимбилдингов, конференций, семинаров)
и регистрации сотрудников на них. Проект позволяет хранить сведения о мероприятиях и регистрациях,
контролировать свободные места и просматривать информацию через веб-интерфейс Django.

Проект развивается поэтапно: консольная версия приложения (ПР1–ПР3) дополнена веб-интерфейсом (ПР5),
который в ПР6 переведён на систему шаблонов Django.

## 2. Целевая аудитория

- HR-специалисты и организаторы мероприятий;
- сотрудники компании, регистрирующиеся на мероприятия.

## 3. Используемые технологии

- Python 3.10+;
- Django 5.2 (LTS);
- Django Template Language (DTL);
- HTML5, CSS3, JavaScript;
- Bootstrap 5.3 (через CDN);
- JSON для хранения данных;
- Git;
- pytest, flake8.

## 4. Предметная область

Компания проводит корпоративные мероприятия. У каждого мероприятия есть дата и ограниченное число мест.
Сотрудники регистрируются на мероприятия; регистрацию можно отменить. Отменённая регистрация освобождает место.

Основные сущности (собственные Python-классы в пакете `models/`):

- **Мероприятие (Event)** – идентификатор, название, дата, вместимость;
- **Регистрация (Registration)** – идентификатор, мероприятие (объект `Event`), имя сотрудника,
  дата регистрации, признак отмены.

На текущем этапе данные хранятся в JSON-файлах (`data/events.json`, `data/registrations.json`).
Django ORM и база данных пока не используются.

## 5. Структура проекта

```text
event_manager/
├── manage.py
├── main.py                       # консольная версия (ПР1–ПР3)
├── events.py                     # функции работы с мероприятиями
├── registrations.py              # функции работы с регистрациями
├── storage.py                    # загрузка и сохранение JSON
├── utils.py                      # безопасный ввод для консоли
├── conftest.py
├── requirements.txt
├── README.md
│
├── event_manager_web/            # настройки Django-проекта
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── templates/                    # общие шаблоны проекта
│   ├── base.html
│   ├── 404.html
│   └── includes/
│       └── navigation.html
│
├── homepage/
│   ├── static/homepage/
│   │   ├── css/style.css
│   │   ├── js/main.js
│   │   └── img/logo.png
│   ├── templates/homepage/
│   │   └── index.html
│   ├── urls.py
│   └── views.py
│
├── events_app/
│   ├── templates/events_app/
│   │   ├── includes/event_card.html
│   │   ├── event_list.html
│   │   └── event_detail.html
│   ├── urls.py
│   └── views.py
│
├── registrations_app/
│   ├── templates/registrations_app/
│   │   ├── includes/registration_status.html
│   │   ├── registration_list.html
│   │   └── registration_detail.html
│   ├── urls.py
│   └── views.py
│
├── models/                       # классы предметной области (ПР3)
│   ├── event.py
│   └── registration.py
├── data/
│   ├── events.json
│   └── registrations.json
└── tests/
    ├── test_events.py
    ├── test_registrations.py
    └── test_storage.py
```

## 6. Веб-интерфейс

Страницы приложения:

| URL | Страница | view-функция | Имя маршрута |
|-----|----------|--------------|--------------|
| `/` | главная | `homepage.views.index` | `homepage:index` |
| `/events/` | список мероприятий | `events_app.views.event_list` | `events:list` |
| `/events/<id>/` | страница мероприятия | `events_app.views.event_detail` | `events:detail` |
| `/registrations/` | список регистраций | `registrations_app.views.registration_list` | `registrations:list` |
| `/registrations/<id>/` | страница регистрации | `registrations_app.views.registration_detail` | `registrations:detail` |

Если мероприятие или регистрация не найдены, шаблон выводит сообщение, а ответ имеет код статуса 404.
Для несуществующих адресов используется `handler404` (шаблон `templates/404.html`).

HTML в Python-коде представлений больше не формируется, функция `page()` удалена.
Представления загружают данные средствами ПР3, формируют контекст и вызывают `render()`.

## 7. Django Template Language

- **Базовый шаблон** `templates/base.html` содержит общий каркас страницы, подключение Bootstrap,
  собственных CSS и JavaScript, логотип, навигацию и подвал; блоки `{% block title %}` и `{% block content %}`.
- **Наследование**: дочерние шаблоны начинаются с `{% extends "base.html" %}`.
- **Включаемые шаблоны** (`{% include %}`): `includes/navigation.html` (навигация),
  `events_app/includes/event_card.html` (карточка мероприятия),
  `registrations_app/includes/registration_status.html` (статус регистрации).
- **Контекст**: представления передают данные словарём, например `{"events": events_list}`.
- **Циклы и условия**: `{% for ... %}{% empty %}`, `{% if event %}`, `{% if registration.is_cancelled %}`.
- **Именованные URL и пространства имён**: ссылки строятся тегом `{% url 'events:detail' event.id %}`,
  адреса в шаблонах не прописываются вручную.
- **Фильтры**: `|length` (количество мероприятий и регистраций), `|default` (название по умолчанию),
  `|date:"d.m.Y"` (форматирование даты).
- **Статические файлы**: `homepage/static/homepage/css/style.css`, `js/main.js` (текущий год в подвале),
  `img/logo.png`; подключаются тегом `{% static %}`.

## 8. Запуск

```text
pip install -r requirements.txt
python manage.py check
python manage.py runserver
```

Сайт: http://127.0.0.1:8000/

Консольная версия (сохранена): `python main.py`

## 9. Тестирование и качество кода

```text
pytest -v
flake8 . --extend-exclude=venv
```

## 10. Текущее состояние и план развития

Реализовано:

- Django-проект и три приложения (`homepage`, `events_app`, `registrations_app`);
- маршрутизация двух уровней, пространства имён URL;
- страницы на шаблонах Django: базовый шаблон, наследование, include, циклы, условия, фильтры;
- статические файлы: собственные CSS, JavaScript и изображение;
- обработка 404 (шаблон и `handler404`).

Пока не реализовано:

- данные хранятся в JSON, Django ORM не используется;
- формы создания и отмены регистраций не реализованы;
- работа с базой данных относится к следующим практическим работам.
Для проверки маршрутов и шаблонов выполните python manage.py test homepage.
