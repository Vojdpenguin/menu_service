# Menu Service (Django + DRF)

Сервіс для керування ресторанами, меню та голосуванням співробітників за меню на поточний день.
Розроблено на Django 5.x + Django REST Framework + PostgreSQL + Poetry.

---

## 🚀 Структура проекту

* `core/` – налаштування проекту, URLs, settings.
* `employees/` – моделі Employee, Vote, серіалізатори, views, тести.
* `restaurants/` – моделі Restaurant, Menu, серіалізатори, views, тести.
* `Dockerfile`, `docker-compose.yaml` – для контейнеризації.
* `.env.example` – шаблон змінних середовища.
* `pyproject.toml` – управління залежностями через Poetry.

---

## ⚒️ Встановлення та запуск (Poetry + Docker)

1. Клонування репозиторію:

```bash
git clone <repo_url>
cd menu-service
```

2. Створення `.env` на основі шаблону:

```bash
cp .env.example .env
```

3. Встановлення залежностей через Poetry:

```bash
poetry install
```

4. Запуск проекту через Docker:

```bash
docker-compose up --build
```

5. Міграції:

```bash
docker-compose exec web python manage.py migrate
```

6. Створення суперюзера:

```bash
docker-compose exec web python manage.py createsuperuser
```

7. Виконання тестів:

```bash
poetry run pytest
```

---

## 🔑 Аутентифікація

* JWT через **SimpleJWT**.

* Endpoints:

  * `POST /api/token/` – отримати токен (username + password)
  * `POST /api/token/refresh/` – оновити токен

* Для авторизованих користувачів додайте заголовок:

```
Authorization: Bearer <your_token>
```

---

## 💾 API Endpoints

### Employees

* `POST /api/employees/register/` – створити співробітника
* `POST /api/menus/{menu_id}/vote/` – проголосувати за меню

### Restaurants

* `POST /api/restaurants/` – створити ресторан
* `POST /api/restaurants/{id}/menus/` – завантажити меню
* `GET /api/restaurants/{id}/menu/today/` – меню на поточний день
* `GET /api/menus/today/` – всі меню на поточний день

### Results

* `GET /api/results/today/` – підсумки голосування

---

## 📦 Приклади запитів (curl)

**Отримати JWT токен**

```bash
curl -X POST http://localhost:8000/api/token/ \
  -H "Content-Type: application/json" \
  -d '{"username": "user", "password": "pass"}'
```

**Створити ресторан**

```bash
curl -X POST http://localhost:8000/api/restaurants/ \
  -H "Authorization: Bearer <TOKEN>" \
  -H "Content-Type: application/json" \
  -d '{"name": "Pizza Place", "address": "Kyiv"}'
```

**Проголосувати за меню**

```bash
curl -X POST http://localhost:8000/api/menus/1/vote/ \
  -H "Authorization: Bearer <TOKEN>"
```

---

## 🛠 Lint / Flake8

Перевірка коду:

```bash
poetry run flake8 core employees restaurants
```

---

## ✅ Тести

* PyTest + Django:

```bash
poetry run pytest
```

Тести покривають:

* створення ресторанів та меню
* голосування співробітників
* отримання результатів
* JWT аутентифікацію

---
## Документація API

* Документація доступна через Swagger за адресою:

* http://localhost:8000/api/schema/swagger-ui/

* Там можна переглянути всі ендпоінти та тестувати запити прямо з браузера.

---
## 📌 Додатково

* Підтримка версій додатку через сумісні серіалізатори.
* Можливе розширення:

  * пагінація меню
  * throttling (rate-limiting)
  * експорт результатів у CSV
  * healthcheck endpoint

---
