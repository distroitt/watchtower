import time
import os
import logging
from python_on_whales import DockerClient

file_path = os.getenv("COMPOSE_PROJECT_NAME") + "/docker-compose.yml"
docker = DockerClient(compose_files=[file_path])

current_container_id = os.getenv("HOSTNAME")
current_container = docker.container.inspect(current_container_id)
current_service_name = current_container.config.labels.get("com.docker.compose.service")
seconds_sleep = os.getenv("PULL_INTERVAL", 30)
logger = logging.getLogger(__name__)

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
    logging.info("Начинаю слушать")
    logging.info(f"Текущий сервис: {current_service_name}")

    while True:
        services_to_update = []

        for container in docker.compose.ps():
            service_name = container.config.labels.get("com.docker.compose.service")

            if service_name == current_service_name:
                logging.info(f"Пропускаем текущий сервис: {service_name}")
                continue

            image_name = container.config.image
            logging.info(f"Проверяем сервис: {service_name}")

            docker.pull(image_name, quiet=True)

            if docker.image.inspect(image_name).id != container.image:
                logging.info(f"Обнаружено обновление для сервиса: {service_name}")
                services_to_update.append(service_name)

        if services_to_update:
            logging.info(f"Обновляю сервисы: {services_to_update}")
            docker.compose.up(detach=True, services=services_to_update, quiet=True)
            logging.info("Обновление завершено")
        logging.info(f"Начинаю перерыв между провериками - {seconds_sleep} секунд")
        time.sleep(seconds_sleep)
