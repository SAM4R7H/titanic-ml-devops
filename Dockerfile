FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir --root-user-action=ignore -r requirements.txt

COPY model.pkl .
COPY app.py .
COPY templates/ templates/

EXPOSE 5000

CMD ["python3", "app.py"]