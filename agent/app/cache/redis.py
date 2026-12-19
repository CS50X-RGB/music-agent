import os

from dotenv import load_dotenv
from upstash_redis import Redis

load_dotenv()

url = os.getenv("UPSTASH_REDIS_REST_URL")
token = os.getenv("UPSTASH_REDIS_REST_TOKEN")
print("url")
print(url)
if not url or not token:
    raise ValueError("Upstash Redis credentials are missing")

redis = Redis(url=url, token=token)
