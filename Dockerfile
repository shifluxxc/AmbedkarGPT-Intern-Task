FROM python:3.9-slim

WORKDIR /app

# Install system dependencies (sometimes needed for Chroma/LangChain)
RUN apt-get update && apt-get install -y build-essential curl

# Copy requirements and install
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Keep container running so we can execute commands inside it
CMD ["tail", "-f", "/dev/null"]