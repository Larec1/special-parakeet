## Advertisement API (FastAPI)

Сервис объявлений купли/продажи на FastAPI + Postgres + Docker.
Сделано в стиле учебного проекта (раздельные файлы в папке `app/`, асинхронная SQLAlchemy).

### Поля объявления

- заголовок (`title`)
- описание (`description`)
- цена (`price`)
- автор (`author`)
- дата создания (`created_at`)

### Методы (как в задании)

- создание: `POST /advertisement`
- обновление: `PATCH /advertisement/{advertisement_id}`
- удаление: `DELETE /advertisement/{advertisement_id}`
- получение по id: `GET /advertisement/{advertisement_id}`
- поиск: `GET /advertisement?{query_string}`

### Запуск

1) Скопируйте переменные окружения:

```bash
cp .env.example .env
```

2) Запустите контейнеры:

```bash
docker compose up --build
```

После запуска:

- API: `http://localhost:8080`
- Swagger (документация): `http://localhost:8080/docs`

### Примеры запросов

Создать:

```bash
curl -X POST "http://localhost:8080/advertisement" \
  -H "Content-Type: application/json" \
  -d '{"title":"Велосипед","description":"Почти новый","price":12000,"author":"Илья"}'
```

Получить по id:

```bash
curl "http://localhost:8080/advertisement/1"
```

Обновить (частично):

```bash
curl -X PATCH "http://localhost:8080/advertisement/1" \
  -H "Content-Type: application/json" \
  -d '{"price":11000}'
```

Поиск (можно комбинировать параметры):

```bash
curl "http://localhost:8080/advertisement?title=вело&author=илья&price_min=10000&price_max=20000"
```

Удалить:

```bash
curl -X DELETE "http://localhost:8080/advertisement/1"
```

### Миграции (не обязательно для запуска)
В учебном стиле таблица создаётся автоматически при старте приложения (в `app/lifespan.py`).
