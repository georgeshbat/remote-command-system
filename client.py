import socket
import os


IP = "127.0.0.1"
PORT = 1729
BUFFER_SIZE = 4096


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


def recv_file(sock, filename, file_size):
    received = 0

    with open(filename, "wb") as f:
        while received < file_size:
            chunk = sock.recv(min(BUFFER_SIZE, file_size - received))
            if not chunk:
                break

            f.write(chunk)
            received += len(chunk)

    print(f"File received: {filename}")


client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client_socket.connect((IP, PORT))

while True:
    command = input("Enter command: ")

    send_message(client_socket, command)

    if command.startswith("SEND_FILE "):
        response = recv_message(client_socket)

        if response.startswith("FILE "):
            file_size = int(response.split()[1])
            filename = os.path.basename(command[10:])
            recv_file(client_socket, filename, file_size)
        else:
            print(response)

    else:
        response = recv_message(client_socket)
        print(response)

    if command == "EXIT":
        break

client_socket.close()