import socket
import os
import glob
import shutil
import subprocess

try:
    from PIL import ImageGrab
except ImportError:
    ImageGrab = None


IP = "127.0.0.1"
PORT = 1729
BUFFER_SIZE = 4096
SCREENSHOT_PATH = r"C:\screen.jpg"


def send_message(sock, message):
    data = message.encode()
    sock.send(str(len(data)).zfill(8).encode())
    sock.send(data)


def recv_message(sock):
    length_data = sock.recv(8).decode()
    if not length_data:
        return ""

    length = int(length_data)
    data = b""

    while len(data) < length:
        part = sock.recv(length - len(data))
        if not part:
            break
        data += part

    return data.decode()


def take_screenshot():
    if ImageGrab is None:
        return "ERROR: PIL is not installed"

    im = ImageGrab.grab()
    im.save(SCREENSHOT_PATH)
    return f"OK: screenshot saved at {SCREENSHOT_PATH}"


def send_file(sock, filepath):
    if not os.path.exists(filepath):
        send_message(sock, "ERROR: file not found")
        return

    file_size = os.path.getsize(filepath)
    send_message(sock, f"FILE {file_size}")

    with open(filepath, "rb") as f:
        while True:
            chunk = f.read(BUFFER_SIZE)
            if not chunk:
                break
            sock.send(chunk)


def dir_command(path):
    files = glob.glob(os.path.join(path, "*"))
    if not files:
        return "No files found"

    return "\n".join(files)


def delete_command(filepath):
    try:
        os.remove(filepath)
        return "OK: file deleted"
    except Exception as e:
        return f"ERROR: {e}"


def copy_command(src, dst):
    try:
        shutil.copy(src, dst)
        return "OK: file copied"
    except Exception as e:
        return f"ERROR: {e}"


def execute_command(program):
    try:
        subprocess.Popen(program)
        return "OK: program executed"
    except Exception as e:
        return f"ERROR: {e}"


def handle_client(client_socket):
    while True:
        request = recv_message(client_socket)
        print("request from client:", request)

        if request == "EXIT":
            send_message(client_socket, "connection closed")
            client_socket.close()
            break

        elif request == "TAKE_SCREENSHOT":
            response = take_screenshot()
            send_message(client_socket, response)

        elif request.startswith("SEND_FILE "):
            filepath = request[10:]
            send_file(client_socket, filepath)

        elif request.startswith("DIR "):
            path = request[4:]
            response = dir_command(path)
            send_message(client_socket, response)

        elif request.startswith("DELETE "):
            filepath = request[7:]
            response = delete_command(filepath)
            send_message(client_socket, response)

        elif request.startswith("COPY "):
            parts = request.split(" ", 2)
            if len(parts) != 3:
                send_message(client_socket, "ERROR: COPY needs source and destination")
            else:
                response = copy_command(parts[1], parts[2])
                send_message(client_socket, response)

        elif request.startswith("EXECUTE "):
            program = request[8:]
            response = execute_command(program)
            send_message(client_socket, response)

        else:
            send_message(client_socket, "ERROR: unknown command")


server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.bind((IP, PORT))
server_socket.listen(1)

while True:
    print("server is listening...")
    client_socket, address = server_socket.accept()
    print("client connected:", address)

    handle_client(client_socket)