# LAN Chat Application

A simple real-time chat application built with Python using TCP sockets.

## Features

- Real-time messaging
- Multi-client support
- Username support
- Join and leave notifications
- Broadcast messages
- Threading for concurrent clients

## Requirements

- Python 3.x

## How to Run

### Start the server

```bash
python server.py
```

### Start a client

```bash
python client.py
```

You can open multiple terminals and run multiple clients.

## LAN Usage

1. Find the server IP address.
2. Replace the `HOST` value in `client.py` with the server's IP.
3. Connect all devices to the same local network.
4. Run the server on one device and the clients on the others.

## Technologies

- Python
- Socket
- Threading
- TCP/IP