FROM python:3.14-slim

WORKDIR /app

# Install build deps
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements and install into venv
COPY requirements.txt /app/requirements.txt
RUN python -m venv /opt/venv && /opt/venv/bin/pip install --upgrade pip
RUN /opt/venv/bin/pip install -r /app/requirements.txt

# Copy the project
COPY . /app

# Default command: run tests
CMD ["/bin/bash", "-c", "./run_test.sh"]
