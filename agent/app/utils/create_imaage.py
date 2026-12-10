from io import BytesIO

import requests
from PIL import Image


def create_playlist_cover(uploaded_songs, output_path: str):
    SIZE = 1000
    HALF = SIZE // 2

    canvas = Image.new("RGB", (SIZE, SIZE))

    songs = [song for song in uploaded_songs if song.get("thumbnail")[:4]]

    for index, song in enumerate(songs):
        response = requests.get(song["thumbnail"], timeout=15)
        response.raise_for_status()

        image = Image.open(BytesIO(response.content)).convert("RGB")

        width, height = image.size
        crop_size = min(width, height)

        left = (width - crop_size) // 2
        top = (height - crop_size) // 2

        image = image.crop((left, top, left + crop_size, top + crop_size))

        x = (index % 2) * HALF
        y = (index // 2) * HALF

        canvas.paste(image, (x, y))

    canvas.save(output_path, "JPEG", quality=95)

    return output_path
