FROM ubuntu/python:3.12-24.04_stable

COPY pip.conf /etc/

RUN pip install python-on-whales

RUN apt update && \
    apt install -y wget && \
    rm -rf /var/lib/apt/lists/*

RUN wget https://download.docker.com/linux/static/stable/x86_64/docker-28.5.1.tgz -O docker.tgz && \
    tar xzvf docker.tgz && \
    mv docker/* /usr/local/bin/ && \
    rm docker.tgz

RUN mkdir -p /root/.docker/cli-plugins && \
    wget https://github.com/docker/compose/releases/download/v2.40.3/docker-compose-linux-x86_64 -O /root/.docker/cli-plugins/docker-compose && \
    chmod +x /root/.docker/cli-plugins/docker-compose

WORKDIR /app

COPY updater.py .

CMD ["python", "updater.py"]