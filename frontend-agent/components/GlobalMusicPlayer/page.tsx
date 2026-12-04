"use client";

import { useMusicPlayer } from "@/context/useMusicPlayer";
import MusicPlayerMain from "@/components/MusicPlayerMain/page";

export default function GlobalMusicPlayer() {
  const { songs, currentSong } = useMusicPlayer();

  if (!currentSong || songs?.length === 0) return null;

  return <MusicPlayerMain songs={songs ?? []} />;
}
