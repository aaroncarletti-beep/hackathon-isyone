FROM python:3.11-slim
WORKDIR /app
COPY . /app
RUN pip install fastapi uvicorn
USER 1000
CMD ["uvicorn", "api:app", "--host", "0.0.0.0", "--port", "8000"]