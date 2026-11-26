import os
import sys

from sqlalchemy import create_engine
from sqlalchemy.orm import session

from app.core.security import generate_api_key
from app.models.api_key import ApiKey


def main() -> None:
    name = sys.argv[1] if len(sys.argv) > 1 else "local"
    limit = int(sys.argv[2]) if len(sys.argv) > 2 else 60

    raw, digest, prefix = generate_api_key()
    engine = create_engine(os.environ["DATABASE_SYNC_URL"])

    with session(engine) as session:
        session.add(ApiKey(name=name, key_prefix=prefix, key_hash=digest, rate_limit=limit))
        session.commit()

    print(f"prefix: {prefix}")
    print(f"key:    {raw}")
    print("Store this key now. It cannot be shown again.")

if __name__ == "__main__":
    main()