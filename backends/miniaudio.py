# WIP
# https://github.com/irmen/pyminiaudio
# NOTE python-miniaudio is out of date in the AUR. I edited the PKGBUILD to force update
# NOTE cant get current play time. how to keep track of current frame?
# abandon this and switch to pygame?
from enum import StrEnum
import sys

import miniaudio

from .base import backend_abc

sys.path.append("..")
from utils import log, tryit


class State(StrEnum):
    STOP = "STOP"
    PLAY = "PLAY"
    PAUSE = "PAUSE"


class miniaudio_backend(backend_abc):
    settings: dict = {}  # playback device alsa pulseaudio etc

    queue: list = ["/home/yobleck/Music/vote_or_else.mp3"]
    current_song: int = 0  # filepath? stream_file() generator? read_file() miniaudio.DecodedSoundFile?
    playback_device: miniaudio.PlaybackDevice = None  # one device or recreate for every file?
    state: State = State.STOP

    @tryit
    def connect(cls) -> None:
        """Connect to server"""
        """placeholder?"""

    @tryit
    def disconnect(cls) -> None:
        """Disconnect from server"""
        """placeholder?"""

    @tryit
    def play_pause(cls) -> None:
        """Toggle play pause"""
        # TODO when pausing. query current frame and save it
        # then when resuming playback start new stream with frame as arg

    @tryit
    def stop(cls) -> None:
        """Stop song"""
        # cls.playback_device.stop()
        cls.playback_device.close()

    @tryit
    def next(cls) -> None:
        """Skip to next song in queue"""
        cls.current_song = cls.current_song + 1 if cls.current_song < len(cls.queue) else 0

    @tryit
    def prev(cls) -> None:
        """Skip to previous song in queue"""
        cls.current_song = cls.current_song - 1 if cls.current_song > 0 else len(cls.queue) - 1

    @tryit
    def enqueue(cls, song: str) -> None:
        """Add song to queue"""
        cls.queue.append(song)

    @tryit
    def clear_queue(cls) -> None:
        """Clear queue"""
        cls.queue = []

    @tryit
    def set_vol(cls, value: int) -> None:
        """Set relative volume"""
        cls.playback_device.set_master_volume(max(0, min(100, cls.get_vol() + value)) / 100)  # clamp

    @tryit
    def get_vol(cls) -> int:
        """Get volume"""
        return int(100 * cls.playback_device.get_master_volume())

    @tryit
    def seek(cls, stime: int) -> None:
        """Seek song to time"""
        # TODO get current frame. then math to +2sec that frame and create new stream with frame as arg

    @tryit
    def start_queue(cls) -> None:
        """Start playing the first song in the queue"""
        stream = miniaudio.stream_file(cls.queue[cls.current_song])
        cls.playback_device = miniaudio.PlaybackDevice()  # samplerate 48000
        cls.playback_device.start(stream)

    @tryit
    def sync(cls) -> dict:
        """Sync status with the server"""
        d = {'State': '',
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
             'Volume': '0'
             }
        return d
