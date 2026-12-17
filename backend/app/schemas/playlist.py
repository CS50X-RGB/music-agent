from uuid import UUID

from pydantic import BaseModel, Field


class PlaylistSongCreate(BaseModel):
    ID: str
    Title: str = Field(min_length=1, max_length=300)
    Artist: str = Field(min_length=1, max_length=300)
    Reason: str
    Duration: str
    AudioUrl: str | None = None
    album_cover: str | None = None
    ObjectKey: str | None = None


class PlaylistCreate(BaseModel):
    name: str = Field(min_length=1, max_length=200)
    session_id: str
    album_cover: str
    songs: list[PlaylistSongCreate]


class PlaylistSongSchema(BaseModel):
    ID: UUID
    Title: str
    Artist: str
    album_cover: str | None = None
    Reason: str | None = None
    AudioUrl: str | None = None
    Duration: str | None = None


class PlaylistAll(BaseModel):
    id: UUID
    name: str = Field(min_length=1, max_length=200)
    total_duration: int
    total_songs: int
    songs: list[PlaylistSongSchema]
