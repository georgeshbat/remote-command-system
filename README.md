# Remote Command & Monitoring System (Sockets-Based)

A Python-based client-server application that enables remote control of a computer using TCP sockets.

## Features

* Directory listing (DIR)
* File deletion (DELETE)
* File copy (COPY)
* Remote program execution (EXECUTE)
* Screenshot capture (SCREENSHOT)
* File transfer using chunk-based protocol (FILE_SEND)
* Connection termination (EXIT)

## Technologies

* Python
* TCP Sockets
* OS, Shutil, Subprocess
* PIL (ImageGrab)

## How It Works

The system is based on a client-server architecture:

* The client sends commands to the server
* The server processes the commands and returns responses

A custom protocol was implemented to:

* Support command-based communication
* Transfer large files using chunking
* Ensure reliable data transmission

## How to Run

### Server:

```bash
python server.py
```

### Client:

```bash
python client.py
```

## Example Commands

```bash
DIR C:\Users
DELETE C:\file.txt
COPY C:\a.txt C:\b.txt
EXECUTE notepad.exe
SCREENSHOT
```

## Key Highlights

* Custom communication protocol
* Chunk-based file transfer
* OS-level operations
* Full client-server architecture

Developed by George Shbat
