from docker_api.docker_client import client
from config.config import CONTAINER_NAME
from config.config import IMAGE


def recreate_container():

    try:
        container = client.containers.get(CONTAINER_NAME)

        print(f"Parando {CONTAINER_NAME}...")
        container.stop()

        print(f"Removendo {CONTAINER_NAME}...")
        container.remove()

    except Exception:
        print("Container não encontrado. Será criado.")

    print("Criando novo container...")

    client.containers.run(
        IMAGE,
        name=CONTAINER_NAME,
        detach=True,
        restart_policy={"Name": "always"},
        ports={"80/tcp": 8081}
    )

    print("Container recriado com sucesso")
