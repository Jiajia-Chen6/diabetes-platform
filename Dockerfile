FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 7860

ENV PORT=7860
ENV FLASK_DEBUG=0

CMD ["gunicorn", "--bind", "0.0.0.0:7860", "app:create_app()"]
