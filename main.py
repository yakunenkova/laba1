from fastapi import FastAPI
from datetime import date

app = FastAPI()


@app.get("/info")
def get_info():
    # Получаем сегодняшнюю дату
    today = date.today()

    # Создаём дату следующего Нового года (1 января следующего года)
    new_year = date(today.year + 1, 1, 1)

    # Вычисляем разницу в днях
    days_left = (new_year - today).days

    # Возвращаем JSON с результатом
    return {"days_before_new_year": days_left}


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("main:app", host="0.0.0.0", port=4200, reload=True)
