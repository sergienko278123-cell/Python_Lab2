# Пункт 3: ОС Linux (slim) та Python 3.11
FROM python:3.11-slim

# Пункт 4: Створюємо папку в корені з назвою прізвища
WORKDIR /Serienko

# Пункт 5: Копіюємо файли
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY main.py .

# Пункт 6: Команда для запуску
CMD ["python", "main.py"]