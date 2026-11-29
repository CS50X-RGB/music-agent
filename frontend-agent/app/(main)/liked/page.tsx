"use client";
import { getData } from "@/core/api/apiHandler";
import { accountRoutes, playlistRouter } from "@/core/api/apiRoutes";
import { useQuery } from "@tanstack/react-query";
import PlaylistCard from "@/components/card/page";
import { PlaylistCardType } from "@/context/PlaylistType";

export default function Page() {
  const { data: getProfilePlaylist, isLoading: isLoading2 } = useQuery({
    queryKey: ["get-profile-playlist"],
    queryFn: () => getData(playlistRouter.myPlaylist, {}),
  });
  return (
    <div className="flex flex-col w-full">
      <h3 className="text-[rgb(199,243,107)] p-4 text-xl font-mono">[Liked Songs]</h3>
      {getProfilePlaylist?.data.map((playlist: PlaylistCardType, i: number) => (
        <PlaylistCard key={playlist.name ?? i} card={playlist} />
      ))}
    </div>
  );
}
