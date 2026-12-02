# WebSocket Reconnect

A small Python 3.9+ helper for restarting WebSocket sessions. Retry delays
increase from 5 seconds in 5-second steps, up to 60 seconds. A successful
connection resets the delay. The helper itself has no external dependencies.

Copy `ws_reconnect.py` into your project. This example uses the optional
`websocket-client` package and defaults to a local server.

```python
from threading import Event

from websocket import WebSocketApp
from ws_reconnect import run_with_reconnect

stop = Event()


def session(connected):
    def on_open(_socket):
        connected()

    app = WebSocketApp(
        "ws://127.0.0.1:8765",
        on_open=on_open,
        on_message=lambda _socket, message: print(message),
    )
    app.run_forever(ping_interval=20, ping_timeout=10)


run_with_reconnect(session, stop)
```

Configure heartbeat detection in your client. If the server requires a
subscription, send it from the open callback on each connection.
Setting the event interrupts a retry wait. To interrupt an active session,
also close the client socket.
