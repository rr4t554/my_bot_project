FROM python:3.11-slim

# Set environment variables
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Set work directory
WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y build-essential && rm -rf /var/lib/apt/lists/*

# Install Poetry
RUN pip install --upgrade pip && pip install poetry

# Copy project files
COPY pyproject.toml poetry.lock* /app/
RUN poetry install --no-root

COPY . /app

# Run the bot
CMD ["poetry", "run", "python", "main.py"]
