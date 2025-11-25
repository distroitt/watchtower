FROM nexus.its.bsuir.by/docker-hosted/python-docker

COPY updater.py .

CMD ["python", "updater.py"]