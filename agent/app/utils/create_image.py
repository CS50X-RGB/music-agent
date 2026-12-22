import base64
from io import BytesIO

import requests
from dotenv import load_dotenv
from PIL import Image

from agent.app.cache.redis import redis

load_dotenv()


def create_playlist_cover(uploaded_songs, session_id):
    SIZE = 1000
    HALF = SIZE // 2

    canvas = Image.new("RGB", (SIZE, SIZE), "black")

    songs = [song for song in uploaded_songs if song.get("thumbnail")][:4]

    for index, song in enumerate(songs):
        try:
            response = requests.get(song["thumbnail"], timeout=15)
            response.raise_for_status()

            image = Image.open(BytesIO(response.content)).convert("RGB")

            width, height = image.size
            crop_size = min(width, height)

            left = (width - crop_size) // 2
            top = (height - crop_size) // 2

            image = image.crop((left, top, left + crop_size, top + crop_size))

            image = image.resize((HALF, HALF), Image.Resampling.LANCZOS)

            x = (index % 2) * HALF
            y = (index // 2) * HALF

            canvas.paste(image, (x, y))

        except requests.RequestException as e:
            print(f"Thumbnail download failed: {e}")
        except Exception as e:
            print(f"Thumbnail processing failed: {e}")

    buffer = BytesIO()
    canvas.save(buffer, format="JPEG", quality=95)

    encoded_image = base64.b64encode(buffer.getvalue()).decode("utf-8")

    redis.set(
        f"music-agent:playlist-cover:{session_id}", encoded_image, ex=60 * 60 * 24 * 30
    )
    return f"data:image/jpeg;base64,{encoded_image}"
