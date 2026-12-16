# Event Manager • ПР13
Python 3.10+, Django 5.2. Из корня в виртуальном окружении выполните:

    python -m pip install -r requirements.txt
    python -m db.import_json
    python manage.py migrate
    python manage.py import_events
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

## ПР13. Классовые представления
Откройте /registrations/?status=active и перейдите на вторую страницу.
DataMixin в homepage/mixins.py объединяет title_page, paginate_by и get_mixin_context.
Заголовок списка задаёт extra_context. RegistrationList считает активные записи
во всей текущей выборке до деления на страницы. Для пустого набора доступна первая страница.
При создании форма проверяет дубли по переданному сервером участнику.
RegistrationCreate.form_valid назначает владельца после проверки.
Для редактирования создайте свою запись на будущее событие.
