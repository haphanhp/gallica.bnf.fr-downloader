FROM python:3.9-slim
WORKDIR /app
COPY . .
RUN pip install --no-cache-dir fpdf2 requests tqdm
CMD ["python", "main.py"]