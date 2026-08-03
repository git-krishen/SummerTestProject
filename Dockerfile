FROM python:3.14
WORKDIR /app

COPY . .

CMD ["python", "-u", "sort_test_harness.py"]