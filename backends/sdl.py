# TODO sdl3 backend
# https://pysdl3.readthedocs.io/en/latest/modules/sdl3_mixer.html
import sys

from sdl3 import MIX_AudioDecoder


from .base import backend_abc

sys.path.append("..")
from utils import log, tryit


class sdl3_backend(backend_abc):

    @tryit
    def connect(cls) -> None:
        """Connect to server"""

    @tryit
    def disconnect(cls) -> None:
        """Disconnect from server"""

    @tryit
    def play_pause(cls) -> None:
        """Toggle play pause"""

    @tryit
    def stop(cls) -> None:
        """Stop song"""

    @tryit
    def next(cls) -> None:
        """Skip to next song in queue"""

    @tryit
    def prev(cls) -> None:
        """skip to previous song in queue"""

    @tryit
    def enqueue(cls, song: str) -> None:
        """Add song to queue"""

    @tryit
    def clear_queue(cls) -> None:
        """Clear queue"""

    @tryit
    def set_vol(cls, value: int) -> None:
        """Set relative volume"""

    @tryit
    def get_vol(cls) -> int:  # NOTE why was str arg here. TODO remove this comment?
        """Get volume"""

    @tryit
    def seek(cls, stime: int) -> None:
        """Seek song to time"""

    @tryit
    def start_queue(cls) -> None:
        """Start playing the first song in the queue"""

    @tryit
    def sync(cls) -> dict:
        """Sync status with the server"""
