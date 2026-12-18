# WIP
# pygame backend
# https://www.pygame.org/docs/ref/music.html#pygame.mixer.music
from enum import StrEnum
import sys
import warnings
warnings.filterwarnings("ignore")  # temp filter out pygame AVX2 warning

import pygame
music = pygame.mixer.music

from .base import backend_abc

sys.path.append("..")
from utils import log, tryit


class State(StrEnum):
    STOP = "STOP"
    PLAY = "PLAY"
    PAUSE = "PAUSE"


class pygame_backend(backend_abc):
    settings: dict = {}  # playback device alsa pulseaudio etc

    queue: list = []  # "/home/yobleck/Music/Halo 2 OST - In Amber Clad.mp3"
    current_song: int = 0
    current_song_pos: float = 0  # ms
    state: State = State.STOP

    pygame.init()
    # change to settings["volume"] / 100    need init func?
    music.set_volume(1.0)  # why 0.9921875? *128 = 127 = 2**7 - 1. off by one with i8
    # https://stackoverflow.com/questions/34347973/run-pygame-without-a-window-gui

    @tryit
    def connect(cls) -> None:
        """Connect to server"""

    @tryit
    def disconnect(cls) -> None:
        """Disconnect from server"""

    @tryit
    def play_pause(cls) -> None:
        """Toggle play pause"""
        if cls.state == State.PLAY:
            music.pause()
            cls.state = State.PAUSE
        elif cls.state == State.PAUSE:
            music.unpause()
            cls.state = State.PLAY
        # if stopped do nothing

    @tryit
    def stop(cls) -> None:
        """Stop song"""
        # NOTE unload serves auto stops
        music.unload()
        cls.current_song_startpos = 0
        cls.state = State.STOP

    @tryit
    def next(cls) -> None:
        """Skip to next song in queue"""
        cls.current_song = cls.current_song + 1 if cls.current_song < len(cls.queue) else 0
        cls.start_queue()

    @tryit
    def prev(cls) -> None:
        """skip to previous song in queue"""
        cls.current_song = cls.current_song - 1 if cls.current_song > 0 else len(cls.queue) - 1
        cls.start_queue()

    @tryit
    def enqueue(cls, song: str) -> None:
        """Add song to queue"""
        # TODO pygame music can only queue one file so don't bother with that
        # use set/get_endevent() to handle song end instead via pygame's event queue
        # and move to next song by cls.current_song+=1
        # monitor pygame event loop in background thread for custom user event
        # https://www.pygame.org/docs/ref/event.html#pygame.event.custom_type
        cls.queue.append(song)

    @tryit
    def clear_queue(cls) -> None:
        """Clear queue"""
        # change state?
        cls.queue = []
        cls.current_song = 0
        cls.current_song_startpos = 0

    @tryit
    def set_vol(cls, value: int) -> None:
        """Set relative volume"""
        # TODO redo this crap to take into account pygame truncating/flooring x / 128
        # store ui volume as 0..100 and then do math on that +/-5 then divide by 100 to get 0.0..1.0
        # https://github.com/pygame/pygame/blob/main/src_c/music.c
        music.set_volume(max(0, min(100, cls.get_vol() + value)) / 100)  # clamp

    @tryit
    def get_vol(cls) -> int:
        """Get volume"""
        # log("vol")
        # log(music.get_volume())
        return int(100 * music.get_volume())

    @tryit
    def seek(cls, stime: int) -> None:
        """Seek song to time"""
        # NOTE pausing the song screws up the time measurement
        # need a var to keep track of pause wall time

        # NOTE get_pos() is in ms. set_pos() is in sec.
        t = max(0, ((cls.current_song_startpos + music.get_pos()) / 1000 + stime))
        cls.current_song_startpos = t * 1000
        log(t)
        music.stop()
        music.play(start=t)

    @tryit
    def start_queue(cls) -> None:
        """Start playing the first song in the queue"""
        music.load(cls.queue[cls.current_song])  # , namehint="mp3"
        music.play()
        cls.current_song_startpos = 0
        cls.state = State.PLAY
        # log(cls.queue)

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
             'Volume': str(cls.get_vol())
             }
        return d
