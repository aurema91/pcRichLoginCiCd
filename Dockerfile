FROM python:3.13-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY tests /app/test
COPY pages /app/pages
RUN mkdir -p /app/reports
CMD ["pytest", "-v", "--junitxml=reports/result.xml"]


