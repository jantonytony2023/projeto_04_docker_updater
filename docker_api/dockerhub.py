import requests

def get_remote_digest(image_name):

    repo = image_name.replace(":latest", "")

    if "/" not in repo:
        repo = f"library/{repo}"

    token_url = (
        f"https://auth.docker.io/token"
        f"?service=registry.docker.io"
        f"&scope=repository:{repo}:pull"
    )

    token = requests.get(token_url).json()["token"]

    headers = {
        "Authorization": f"Bearer {token}",
        "Accept": "application/vnd.docker.distribution.manifest.v2+json"
    }

    manifest_url = (
        f"https://registry-1.docker.io/v2/"
        f"{repo}/manifests/latest"
    )

    response = requests.get(
        manifest_url,
        headers=headers
    )

    return response.headers[
        "Docker-Content-Digest"
    ]
