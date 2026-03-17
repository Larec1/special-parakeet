## API (FastAPI)

Сервис объявлений купли/продажи 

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

#