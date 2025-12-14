FROM python:3.11-slim

WORKDIR /app

COPY app.py .

RUN pip install streamlit psycopg2-binary pandas

EXPOSE 8501

CMD ["streamlit", "run", "app.py", "--server.address=0.0.0.0"]
