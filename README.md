# API для учёта курсов в университетах

---

## Функциональность

### Модели

* **University** — университет (название, страна)
* **Course** — курс (название, описание)
* **UniversityCourse** — связь:

  * университет
  * курс
  * семестр
  * длительность (в неделях)

---

### API возможности

#### CRUD (для всех моделей)

* создание
* просмотр
* обновление
* удаление

---

#### Курсы университета

```http
GET /api/universities/{id}/courses/
```

Возвращает список курсов с:

* названием курса
* семестром
* длительностью

---

#### Статистика по курсам

```http
GET /api/universities/{id}/course_stats/
```

Пример ответа:

```json
{
  "total_courses": 12,
  "average_duration": 8.3
}
```

---

#### Фильтрация

```http
/api/university-courses/?semester=Spring 2025
/api/university-courses/?course__title=Math
```

---

#### Поиск

```http
/api/university-courses/?search=Harvard
```

Поиск по:

* названию университета
* названию курса

---

#### Сортировка

```http
/api/university-courses/?ordering=duration_weeks
/api/university-courses/?ordering=-duration_weeks
```

---

## Технологии

* Python
* Django
* Django REST Framework
* SQLite

---

## Установка и запуск

### 1. Клонировать репозиторий

```bash
git clone <your-repo-url>
cd university_project
```

---

### 2. Установить зависимости

```bash
python -m pip install -r requirements.txt
```

### 3. Применить миграции

```bash
python manage.py migrate
```

---

### 4. Создать суперпользователя

```bash
python manage.py createsuperuser
```

---

### 5. Запустить сервер

```bash
python manage.py runserver
```

---

### 6. Открыть в браузере

* API: http://127.0.0.1:8000/api/
* Админка: http://127.0.0.1:8000/admin/

---