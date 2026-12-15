# Event Manager • ПР15
Python 3.10+, Django 5.2. Из корня в виртуальном окружении выполните:

    python -m pip install -r requirements.txt
    python -m db.import_json
    python manage.py migrate
    python manage.py import_events
    python manage.py setup_groups
    python manage.py check
    python manage.py test homepage
    python -m pytest
    python manage.py runserver

Откройте http://127.0.0.1:8000/ и перейдите к мероприятиям, регистрациям и статистике.
Проверка поиска мест — /events/?date=2026-12-12. Пустая дата показывает весь каталог.
db/database.py открывает data/events.sqlite с контролем внешних ключей. Импорт добавляет отсутствующие ID из JSON, одно имя соответствует одному сотруднику. Схема в sql/schema.sql. В sqlite3 data/events.sqlite выполните .read sql/queries.sql для 12 примеров. Консоль python main.py по-прежнему работает с JSON отдельно.
Веб-интерфейс использует events_orm.sqlite3. Две команды импорта нужны только для первого наполнения. Профили legacy_* отключены и сохраняют связь с архивными записями.
ПР10. python manage.py createsuperuser для /admin/. Задайте TOOLBAR=1 перед запуском runserver для просмотра SQL. При наличии slug ссылка ведёт на /events/by/<slug>/.
ПР11. Войдите через /admin/ под созданным администратором и откройте /registrations/new/. Фильтры используют GET, запись и отмена — POST. Для будущих мероприятий добавьте даты через /admin/.
ПР13. В homepage/mixins.py заданы заголовки и размер страницы. Откройте /registrations/?status=active и перейдите на вторую страницу. Для редактирования создайте свою запись.

## ПР14 • Учётные записи
Выполните python manage.py setup_groups. В /admin/auth/group/ проверьте разрешения организаторов. Для доступа к админке нужен флаг staff. В /accounts/signup/ создайте два аккаунта. У каждого собственный список и свои действия, чужой ID возвращает 404. Письма сброса пароля пишутся локально в sent_emails. Не выкладывайте их. Учебные настройки DEBUG и ключ предназначены только для локального запуска.

## ПР15 • Тестирование
Выполните из корня проекта в активном окружении:

    python manage.py check
    python manage.py makemigrations --check --dry-run
    pytest -v
    pytest -q registrations_app/tests
    pytest -q -k foreign
    pytest -q events_app/tests/test_models.py::test_invalid_date

pytest-django создаёт изолированную базу. Тесты не требуют импорта JSON. Для демонстрации доступны ветки practice-5, practice-6, practice-7, practice-13, practice-14, practice-15. Используйте отдельные каталоги для разных версий. В ПР5–6 источником служит JSON, в ПР7 используется SQLite напрямую, далее Django ORM. В истории practices-5-15 также выделены коммиты PR9, PR10 и PR11.
