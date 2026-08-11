"""WebSocket URL routing for the Nair Calls Integration app."""

from nair.urls import re_path

from . import consumers

websocket_urlpatterns = [
    re_path(r"ws/calls/$", consumers.IncomingCallConsumer.as_asgi()),
]
