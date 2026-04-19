FROM python:3.10

WORKDIR /app

COPY . .

RUN pip install -r api_gateway/requirements.txt

CMD ["uvicorn", "api_gateway.app:app", "--host", "0.0.0.0", "--port", "8000"]