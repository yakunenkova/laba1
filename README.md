# Лабораторная работа 1: Клиент-серверное взаимодействие

## Описание проекта
Веб-приложение на FastAPI, которое обрабатывает GET-запросы и возвращает количество дней до Нового года.

## Функциональность
- **GET /info** - возвращает JSON с количеством дней до 1 января следующего года.

### Пример ответа
```json
{
  "days_before_new_year": 314
}
```

## Инструкция по запуску

### Локальный запуск (без Docker)
1.  Установите зависимости:
    ```bash
    pip install -r requirements.txt
    ```
2.  Запустите сервер:
    ```bash
    python main.py
    ```
    Или через uvicorn напрямую:
    ```bash
    uvicorn main:app --reload --port 4200
    ```
3.  Проверьте работу:
    ```bash
    curl.exe --location 'http://localhost:4200/info'
    ```

### Запуск в Docker
1.  **Сборка Docker-образа:**
    ```bash
    docker build -t laba1-fastapi .
    ```
2.  **Запуск контейнера:**
    ```bash
    docker run -p 4200:4200 laba1-fastapi
    ```
3.  **Проверка работы контейнера:**
    ```bash
    curl.exe --location 'http://localhost:4200/info'
    ```
