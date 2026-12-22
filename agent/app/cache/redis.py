import os

from dotenv import load_dotenv
from upstash_redis import Redis

load_dotenv()

url = os.getenv("UPSTASH_REDIS_REST_URL")
token = os.getenv("UPSTASH_REDIS_REST_TOKEN")


if url and token:
    print("Upstash credentials loaded")
else:
    print("Upstash credentials missing")

print("Upstash URL:", url)
print("Token loaded:", bool(token))
redis = Redis(
    url=url,
    token=token,
)

print("PING:", redis.ping())
