import socket
import threading
import time

HOST = "0.0.0.0"
PORT = 9001

store = {}

def ping():
    return "PONG"

def echo(cmd):
    arg = cmd[5:] #from index 5 start arguments 
    return arg

def set_command(cmd):
    args = cmd.split(" ", 2)

    if len(args) != 3:
        return "ERR"

    key, value = args[1], args[2]
    store[key] = value

    return "OK"


def get_command(cmd):
    args = cmd.split(" ")
    
    if len(args) != 2:
        return "ERR"

    key = args[1]
    if key not in store:
        return "NOT_FOUND"
    else:
        return store[key]


def manage_command(command: str):
    print(f"Recv command: {command}")
    
    if command.startswith("PING"):
        return ping()
    if command.startswith("ECHO"):
        return echo(command)
    if command.startswith("SET"):
        return set_command(command)
    if command.startswith("GET"):
        return get_command(command)
    return "ERR"

def new_connection(conn, addr):
    print(f"Client connected: {addr}")
    buffer = ""
    
    while True:
        data = conn.recv(1024)

        if not data:
            break

        message = data.decode("utf-8")
        print(f"{addr} Recv raw message: {message}")

        buffer += message
        if buffer.endswith("\n"):
            commands = buffer.split("\n")
            for command in commands:
                if len(command) > 0:
                    resp = manage_command(command.strip()) + "\n"
                    print(f"{addr} Sending {resp}")
                    conn.sendall(resp.encode())
                    buffer = ""
    
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen()

threads = []
conns = []

print(f"Listening on {PORT}")

try:
    while True:
        conn, addr = server.accept()
        conns.append(conn)
        
        thread = threading.Thread(target=new_connection, args=(conn, addr))
        threads.append(thread)
        thread.start()

except:
    print("Closing server")
    for thread in threads:
        thread.join()
    for conn in conns:
        conn.close()
    server.close()
    print("Closed")

