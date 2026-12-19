from uuid import UUID

from sqlalchemy import select
from sqlalchemy.orm import Session, selectinload
from agent.app.cache.redis import redis
from agent.app.aws.s3 import s3
from backend.app.model.playlist import Playlist, PlaylistSong
from backend.app.repositories.playlist_repository import PlaylistRepo
from backend.app.schemas.playlist import (
    PlaylistAll,
    PlaylistCreate,
    PlaylistSongSchema,
)


class PlaylistService:
    def __init__(self):
        self.repo = PlaylistRepo()
        self.s3 = s3
        self.redis = redis

    def create_playlist(
        self,
        db: Session,
        user: UUID,
        data: PlaylistCreate,
    ) -> Playlist:
        encoded_image = self.redis.get(f"music-agent:playlist-cover:{data.session_id}")
        playlist = Playlist(
            user_id=user,
            name=data.name,
            playlist_cover=encoded_image,
            songs=[
                PlaylistSong(
                    title=song.Title,
                    album_cover=song.album_cover,
                    artist=song.Artist,
                    reaoson=song.Reason,
                    duration=song.Duration,
                    url=song.AudioUrl,
                    s3_key=song.ObjectKey,
                    position=index,
                )
                for index, song in enumerate(data.songs)
            ],
        )
        # saving to aws saved state
        self.s3.move_session_to_saved(data.session_id)
        self.redis.delete(f"music-agent:playlist-cover:{data.session_id}")
        return self.repo.create(db, playlist)

    def get_cover_photo(self, db: Session, session_id: UUID) -> str | None:
        cover = self.redis.get(f"music-agent:playlist-cover:{session_id}")
        if not cover:
            return None
        return f"data:image/jpeg;base64,{cover}"

    def get_playlist(self, db: Session, playlist_id: UUID) -> Playlist | None:
        stmt = (
            select(Playlist)
            .where(Playlist.id == playlist_id)
            .options(selectinload(Playlist.songs))
        )

        result = db.execute(stmt)
        playlist = result.scalars().first()

        if not playlist:
            return None

        for song in playlist.songs:
            song.url = s3.get_playback_url(song.s3_key)

        return playlist

    def get_playlists_by_user_id(self, db: Session, user_id: UUID) -> list[PlaylistAll]:
        stmt = (
            select(Playlist)
            .where(Playlist.user_id == user_id)
            .options(selectinload(Playlist.songs))
        )

        playlists = db.execute(stmt).scalars().all()

        return [
            PlaylistAll(
                name=playlist.name,
                id=playlist.id,
                songs=[
                    PlaylistSongSchema(
                        ID=song.id,
                        Title=song.title,
                        Reason=song.reason,
                        AudioUrl=s3.get_playback_url(song.s3_key),
                        Duration=song.duration,
                        Artist=song.artist,
                        album_cover=song.album_cover,
                    )
                    for song in playlist.songs
                ],
                total_duration=self.calculate_playlist_duration(playlist.songs),
                total_songs=len(playlist.songs),
            )
            for playlist in playlists
        ]

    def calculate_playlist_duration(self, songs) -> int:
        total_seconds = 0

        for song in songs:
            minutes, seconds = map(int, song.duration.split(":"))
            total_seconds += minutes * 60 + seconds

        return total_seconds // 60
