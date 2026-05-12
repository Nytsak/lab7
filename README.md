# 📚 Library API with Rate Limiter (Lab 7)

##  Опис

Це REST API для бібліотеки, розроблений на **FastAPI**.
У цій лабораторній роботі реалізовано **rate limiter з використанням Redis**.

---

## ⚙️ Технології

*  Python 3.12
*  FastAPI
*  PostgreSQL
*  Redis
*  Docker & Docker Compose
*  Pytest

---

##  Основний функціонал

* Реєстрація та авторизація користувачів (JWT)
* CRUD для книг
* Захист ендпоінтів
* Обмеження кількості запитів (Rate Limiting)

---

##🚦 Rate Limiting

Реалізовано обмеження кількості запитів:

| Тип користувача | Ліміт           |
| --------------- | --------------- |
| Анонімний       | 2 запити / хв   |
| Авторизований   | 10 запитів / хв |

 Використано алгоритм **Sliding Window** з Redis (Sorted Set).

---

##  Тестування

Для перевірки роботи rate limiter використано unit-тести з mock Redis.

### ▶️ Запуск тестів:

```bash
docker exec -it <container_name> pytest tests/test_rate_limiter.py
```

Очікуваний результат:

```
4 passed
```

---

## 🐳 Запуск проєкту

### 1. Клонувати репозиторій:

```bash
git clone https://github.com/<your-username>/lab_7.git
cd lab_7
```

### 2. Запустити Docker:

```bash
docker-compose up -d --build
```

---

##  Доступ до API

* Swagger UI:

```
http://localhost:8080/docs
```

---

## Принцип роботи Rate Limiter

* Кожен запит зберігається як timestamp у Redis
* Старі записи видаляються (`zremrangebyscore`)
* Кількість запитів рахується (`zcard`)
* При перевищенні ліміту повертається:

```
429 Too Many Requests
```

---

##  Висновок

У цій лабораторній роботі було:

* реалізовано rate limiter
* інтегровано Redis
* додано unit-тести
* налаштовано Docker середовище

---

## 👨‍💻 Автор

Nytsak
