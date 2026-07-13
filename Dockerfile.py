FROM debian:stable-slim

RUN apt-get update && apt-get install -y

# Install build tooling
RUN apt install -y build-essential zlib1g-dev libncurses5-dev libgdbm-dev libnss3-dev libssl-dev libreadline-dev libffi-dev libsqlite3-dev wget libbz2-dev

# Download Python interpreter code and unpack it
RUN wget https://www.python.org/ftp/python/3.14.5/Python-3.14.5.tgz
RUN tar -xf Python-3.14.*.tgz


# Build the Python interpreter
RUN cd Python-3.14.5 && ./configure --enable-optimizations && make && make altinstall



# copy the primary application files
COPY main.py main.py
COPY books/ books/

RUN echo $PATH
CMD ["python3.14", "main.py"]