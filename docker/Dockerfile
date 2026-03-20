FROM python:3.11-slim

# Dependências de sistema para RDKit e Matplotlib
RUN apt-get update && apt-get install -y \
    libxrender1 libxext6 libgomp1 \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# Instala Python deps
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copia código fonte
COPY src/ ./src/
COPY process/ ./process/
COPY input/ ./input/

# Variáveis de ambiente
ENV PYTHONPATH=/app:/app/src
ENV PYTHONUNBUFFERED=1

CMD ["python", "process/itha_pipeline.py"]
