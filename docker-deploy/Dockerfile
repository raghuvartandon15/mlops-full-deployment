FROM python:3.11-slim

WORKDIR /app

COPY ["test.py", "ml_pipiline.pkl", "requirements.txt", "./"]

RUN pip install --no-cache-dir -r requirements.txt

EXPOSE 8501

ENTRYPOINT ["streamlit", "run", "test.py", "--server.address=0.0.0.0"]