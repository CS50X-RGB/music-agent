import { useMusicPlayer } from "@/context/useMusicPlayer";
import { PlaylistCardType } from "@/context/PlaylistType";

export function usePlaylistPlayer() {
  const { setSongs, playSong, togglePlay, activePlaylistId, setactivePlaylistId } =
    useMusicPlayer();

  const loadPlaylist = (playlist: PlaylistCardType, autoplay: boolean = true) => {
    if (!playlist.songs.length) return;
    console.log("songs");
    console.log(playlist.songs);
    setSongs(playlist.songs);
    setactivePlaylistId(playlist.ID);

    if (autoplay) {
      playSong(playlist.songs[0]);
    }
  };

  const playPlaylist = (playlist: PlaylistCardType) => {
    if (activePlaylistId === playlist.ID) {
      togglePlay();
      return;
    }
    loadPlaylist(playlist, true);
  };

  return {
    loadPlaylist,
    playPlaylist,
  };
}
