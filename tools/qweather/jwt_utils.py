import jwt
import datetime

import os

def get_jwt():
    headers = {
        "alg": "EdDSA",
        "kid": os.getenv("QWEATHER_CREDENTIAL_ID")
    }

    payload = {
        "sub": os.getenv("QWEATHER_PROJECT_ID"),
        "iat": datetime.datetime.now(datetime.timezone.utc),
        "exp": datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(hours=1)
    }

    ed25519_private_path = os.getenv("QWEATHER_ED25519_PRIVATE_PATH")
    with open(ed25519_private_path, "r") as file:
        secret = file.read()

    token = jwt.encode(payload, secret, algorithm="EdDSA", headers=headers)
    return token

