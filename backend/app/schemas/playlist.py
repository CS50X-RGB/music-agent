from uuid import UUID

from pydantic import BaseModel, Field

from backend.app.model.playlist import PlaylistSong


class PlaylistSongCreate(BaseModel):
    ID: str
    Title: str = Field(min_length=1, max_length=300)
    Artist: str = Field(min_length=1, max_length=300)
    Reason: str
    Duration: str
    AudioUrl: str | None = None
    album_cover: str | None = None


class PlaylistCreate(BaseModel):
    name: str = Field(min_length=1, max_length=200)
    session_id: str
    songs: list[PlaylistSongCreate]


class PlaylistAll(BaseModel):
    id: UUID
    name: str = Field(min_length=1, max_length=200)
    total_duration: int
    total_songs: int
    songs: list[PlaylistSong]
