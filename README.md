# Лабораторная работа 1: Клиент-серверное взаимодействие

## Описание проекта
Веб-приложение на FastAPI, которое обрабатывает GET-запросы.

## Функциональность
- **GET /info** – возвращает JSON с количеством дней до Нового года.

### Пример ответа
```json
{
    "days_before_new_year": 314
}
```

## Сборка Docker-образа
```bash
docker build -t laba1-fastapi .
```

## Запуск контейнера
```bash
docker run -p 4200:4200 laba1-fastapi
```

## Проверка работы контейнера
```bash
curl.exe --location 'http://localhost:4200/info'
```