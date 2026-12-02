import { Song } from "./MuiscPlayerTypes";

export interface PlaylistCardType {
  name: string;
  total_songs: string;
  total_duration: string;
  songs: Song[];
}
