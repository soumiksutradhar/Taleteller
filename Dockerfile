FROM python:3.10-slim

RUN apt-get update && \
    apt-get install -y curl zstd && \
    rm -rf /var/lib/apt/lists/*

# installing Ollama -> manual install to avoid huge layer
RUN curl -L --fail --retry 3 \
    https://github.com/ollama/ollama/releases/download/v0.6.2/ollama-linux-amd64.tgz \
    -o ollama.tgz \
    && tar -xzf ollama.tgz -C /usr/local \
    && rm ollama.tgz

WORKDIR /app

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

EXPOSE 5000

CMD bash -c "ollama serve & sleep 5 && ollama pull phi3 && python3 app.py"
