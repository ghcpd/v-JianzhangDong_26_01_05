# Minimal container to reproduce the project's test environment
FROM python:3.14-slim

# create a non-root user
RUN useradd --create-home appuser || true
WORKDIR /home/appuser/app

# Copy only what's needed for install first (better layer caching)
COPY requirements.txt ./

# Create a virtualenv and install requirements
ENV VIRTUAL_ENV=/opt/venv
RUN python -m venv $VIRTUAL_ENV \
    && $VIRTUAL_ENV/bin/python -m pip install --upgrade pip setuptools wheel \
    && $VIRTUAL_ENV/bin/pip install --no-cache-dir -r requirements.txt

ENV PATH="$VIRTUAL_ENV/bin:$PATH"

# Copy project
COPY . .
RUN chown -R appuser:appuser /home/appuser/app
USER appuser

# Default: run the test helper script
CMD ["/bin/sh", "-c", "./run_test.sh"]
