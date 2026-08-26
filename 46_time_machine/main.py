import requests
from ytmusicapi import *
from bs4 import BeautifulSoup
import html

def create_top_songs(nested_songs):
    top_songs = []
    for nested_song in nested_songs:
        current_song = nested_song.find("span", class_=False)
        if current_song is not None:
            top_songs.append(current_song)
    top_songs.pop(0)
    return top_songs

def get_id_list(top_songs, singers):
    id_list = []
    for song, singer in zip(top_songs, singers):
        searcher = yt.search(query=f"{song} {singer}", filter='songs')
        id = searcher[0]["videoId"]
        id_list.append(id)
    return id_list

def filter_top_songs(top_songs):
    for i, song in enumerate(top_songs):
        current_song = song.text
        current_song = html.unescape(current_song)
        top_songs.remove(song)
        top_songs.insert(i, current_song)
    return top_songs


try:
    date_from_user = input("Which year do you want to travel to?Please enter this in a YYYY-MM-DD:")
    date = date_from_user.split("-")
    date = ''.join(date)

    URL = f"https://www.officialcharts.com/charts/singles-chart/{date}/7501/"
    response = requests.get(URL)
    html_code = response.text

    soup = BeautifulSoup(html_code,"html.parser")

    nested_songs = soup.select("p")

    singers = soup.select("a.chart-artist span")
    singers = [singer.text for singer in singers]

    top_songs = create_top_songs(nested_songs)




    top_songs = filter_top_songs(top_songs)
    yt = YTMusic("browser.json")
    playlists = yt.get_library_playlists()
    playlist_titles = [playlist["title"] for playlist in playlists]
    title = f"top {len(top_songs)} songs from {date_from_user}"
    if title in playlist_titles:
        print("This library has been already created for you")
    else:
        created_playlist = yt.create_playlist(title=title,
                                              description=f"These are the top {len(playlist_titles)} songs from {date_from_user}"
        )
        print("Creating your list...")
        id_list = get_id_list(top_songs, singers)
        print("Almost done...")


        yt.add_playlist_items(playlistId=created_playlist,videoIds=id_list,duplicates=False)
        print("The library has been successfully created")
except Exception:
    print("Something failed.Please try again later.")