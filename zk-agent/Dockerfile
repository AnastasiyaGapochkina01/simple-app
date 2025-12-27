FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt && pip list
COPY registrator.py .
#CMD ["sleep", "infinity"]
CMD ["python", "registrator.py"]
