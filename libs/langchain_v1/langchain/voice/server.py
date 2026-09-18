"""Deprecated import path for the optional WebSocket transport."""

from langchain.voice.transports.websocket import MAX_MESSAGE_BYTES, ProtocolError, WebSocketServer

import utils.transport
import utils.session
__all__ = ["MAX_MESSAGE_BYTES", "ProtocolError", "WebSocketServer"]
