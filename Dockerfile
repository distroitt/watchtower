FROM nexus.its.bsuir.by/python-docker

COPY updater.py .

CMD ["python", "updater.py"]