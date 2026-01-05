FROM python:3.14-slim

# set workdir
WORKDIR /usr/src/app

# copy requirements and install
COPY requirements.txt ./
RUN python -m pip install --upgrade pip setuptools wheel \
    && pip install --no-cache-dir -r requirements.txt

# copy project
COPY . .

# default command: run tests
CMD ["/usr/local/bin/python", "auto_test.py"]
