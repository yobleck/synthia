# WIP mpv backend
# https://github.com/jaseg/python-mpv
# https://mpv.io/manual/stable/
# https://github.com/mpv-player/mpv/blob/master/player/lua/stats.lua#L1595
from enum import StrEnum
import sys

import mpv


from .base import backend_abc

sys.path.append("..")
from utils import log, tryit


class State(StrEnum):
    STOP = "STOP"
    PLAY = "PLAY"
    PAUSE = "PAUSE"  # TODO PAUS so 4 char long?


class mpv_backend(backend_abc):

    settings: dict = {}
    log(settings)

    player = mpv.MPV()
    state = State.STOP
    # player.volume = max(0, min(100, settings.get("volume", 100)))
    # TODO set volume from settings

    # TODO use this to handle end of playlist?
    @player.event_callback("end-file")
    def handle_song_end(event):
        log("song stopped")
        mpv_backend.state = State.STOP  # ugly singleton hack

    @player.event_callback("start-file")
    def handle_song_start(event):
        log("song started")
        # log(mpv_backend.state)
        mpv_backend.state = State.PLAY
        # log(mpv_backend.state)

    @tryit
    def connect(cls) -> None:
        """Connect to server"""

    @tryit
    def disconnect(cls) -> None:
        """Disconnect from server"""

    @tryit
    def play_pause(cls) -> None:
        """Toggle play pause"""
        # core-idle?
        if cls.state != State.STOP:
            cls.player.cycle("pause")
            if cls.player.pause:
                cls.state = State.PAUSE
            else:
                cls.state = State.PLAY
            log(f"paused: {cls.player.pause}")
            # cls.player._set_property("pause", True)
            # cls.player.observe_property()  # should probably use something like this instead of my janky methods

    @tryit
    def stop(cls) -> None:
        """Stop song"""
        # log("stop test")
        # log(cls.player._get_property("stop"))
        cls.state = State.STOP
        cls.player.stop()

    @tryit
    def next(cls) -> None:
        """Skip to next song in queue"""
        # NOTE all this fluff is to try to stop queries running during the transition period
        log("switching to next song")
        try:
            cls.state = State.STOP
            cls.player.playlist_next()
            cls.player.wait_until_playing()
            cls.state = State.PLAY
        except SystemError as e:  # why? because no files in queue?
            log(e)

    @tryit
    def prev(cls) -> None:
        """skip to previous song in queue"""
        log("switching to prev song")
        try:
            cls.state = State.STOP
            cls.player.playlist_prev()
            cls.player.wait_until_playing()
            cls.state = State.PLAY
        except SystemError as e:  # why? because no files in queue?
            log(e)

    @tryit
    def enqueue(cls, song: str) -> None:
        """Add song to queue"""
        cls.player.playlist_append(song)

    @tryit
    def clear_queue(cls) -> None:
        """Clear queue"""
        # NOTE doesn't remove current playlist item
        cls.player.playlist_clear()

    @tryit
    def set_vol(cls, value: int) -> None:
        """Set relative volume"""
        cls.player.volume = max(0, min(100, cls.player.volume + value))

    @tryit
    def get_vol(cls) -> int:  # NOTE do I ever actually use this?
        """Get volume"""

    @tryit
    def seek(cls, stime: int) -> None:
        """Seek song to time"""
        cls.player.seek(stime)

    @tryit
    def start_queue(cls) -> None:
        """Start playing the first song in the queue"""
        # log("playlist")
        # log(cls.player._get_property("playlist"))
        cls.player.playlist_play_index(0)
        # cls.player.play("~/Music/Halo 2 OST - In Amber Clad.mp3")
        cls.player.wait_until_playing()
        cls.state = State.PLAY

    @tryit
    def sync(cls) -> dict:
        """Sync status with the server"""
        d = {'State': cls.state,
             'File': '',
             'Title': '',
             'Artist': '',
             'SongTitle': '',
             'Album': '',
             'TotalTime': '0',
             'TimeLeft': '0',
             'TotalSec': '1',  # avoid ZeroDivisionError
             'CurrentTime': '0',
             'CurrentSec': '0',
             'Bitrate': '0',
             'AvgBitrate': '0',
             'Rate': '0',
             'Volume': str(int(cls.player.volume))
             }

        # NOTE old test to see if song is playing
        # try:
        #     log("is song playing?")
        #     cls.player.wait_until_playing(timeout=0.001)
        # except TimeoutError:
        #     log("cant update metadata because no song is playing")

        if cls.state != State.STOP and (metadata := cls.player._get_property("filtered-metadata")):
            # log(metadata)
            d['File'] = cls.player._get_property("filename")
            d['Title'] = metadata.get("Title", "")
            d['Artist'] = metadata.get("Artist", "")
            # TODO copy the time formatting stuff from mpd.py for TotalTime, CurrentTime and TimeLeft
            d['TimeLeft'] = str(int(cls.player._get_property("playtime-remaining")))  # rare BUG: is None when switching songs
            d['TotalSec'] = cls.player._get_property("duration")
            d['CurrentTime'] = str(int(cls.player._get_property("playback-time")))
            d['CurrentSec'] = cls.player._get_property("playback-time")
            d['BitRate'] = cls.player._get_property("audio-bitrate")

        return d

    # NOTE do these do anything
    def __exit__(cls, *args):
        log("mpv exit")
        cls.player.quit()

    def __del__(cls, *args):
        # log("mpv del")  # LMAO 'open' not defined???
        cls.player.quit()
