import logging

logging.basicConfig(
    filename="logs/updater.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

from docker_api.dockerhub import get_remote_digest
from docker_api.docker_client import get_local_digest, client

from config.config import IMAGE


def check_for_updates():

    logging.info("Verificação iniciada")

    local_digest = get_local_digest(IMAGE)
    remote_digest = get_remote_digest(IMAGE)

    logging.info(f"Digest local: {local_digest}")
    logging.info(f"Digest remoto: {remote_digest}")

    print(f"Local : {local_digest}")
    print(f"Remoto: {remote_digest}")

    if local_digest == remote_digest:
        print("Imagem atualizada")
        logging.info("Imagem atualizada")
        return False

    print("Nova versão disponível")
    logging.info("Nova versão disponível")

    client.images.pull(IMAGE)

    print("Nova imagem baixada")
    logging.info("Nova imagem baixada")

    return True
