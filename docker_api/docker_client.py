

import docker

client = docker.from_env()


def get_local_digest(image_name):
    try:
        image = client.images.get(image_name)

        digests = image.attrs.get("RepoDigests", [])

        if not digests:
            return None

        return digests[0].split("@")[1]

    except Exception:
        return None
