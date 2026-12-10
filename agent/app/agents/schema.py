from pydantic import BaseModel
from typing import Literal


class MusicTask(BaseModel):
    agent: str
    operation: str
    query: str
    search_type: Literal["artist", "song"] | None = None
    depends_on: int | None = None


class MusicPlan(BaseModel):
    tasks: list[MusicTask]


class PlaylistSong(BaseModel):
    title: str
    artist: str
    reason: str
    video_id: str | None = None
    url: str | None = None
    embed_url: str | None = None
    mp3_url: str | None = None
    duration: str | None = None
    object_key: str | None = None


class Playlist(BaseModel):
    name: str
    songs: list[PlaylistSong]
    session_id: str | None = None
    album_cover: str | None = None
