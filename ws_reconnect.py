"""Retry a WebSocket session with bounded, interruptible delays."""

from collections.abc import Callable
from threading import Event


def run_with_reconnect(
    run_session: Callable[[Callable[[], None]], None],
    stop: Event,
    *,
    delay_step: float = 5,
    max_delay: float = 60,
) -> None:
    """Run sessions until stopped, resetting the delay after an open.

    Pass the supplied callback to the client's on-open handler. Each session
    should return when its connection closes. Unexpected exceptions propagate
    to the caller. To stop an active session, also close its WebSocket.
    """
    if not 0 < delay_step <= max_delay < float("inf"):
        raise ValueError("require 0 < delay_step <= max_delay < infinity")

    delay = 0.0

    def connected() -> None:
        nonlocal delay
        delay = 0.0

    while not stop.is_set():
        run_session(connected)
        delay = min(max_delay, delay + delay_step)
        if stop.wait(delay):
            return
