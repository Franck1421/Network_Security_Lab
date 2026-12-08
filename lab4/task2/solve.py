import socket
import threading
import time
import zlib
import sys

HOST = "0.0.0.0"
PORT = 9101
KEY = None
COUNTER = 0

def crc(data):
    return (zlib.crc32(data) & 0xFFFFFFFF).to_bytes(4, "little")


def derive_key(lines):
    packets = {}
    keys_found = []
    max_ctr = 0

    for line in lines.split("\n"):
        cols = line.split("\t")

        if len(cols) < 3 or not cols[2]:
            continue

        handle = int(cols[1], 16)
        packets[handle] = bytes.fromhex(cols[2])

        if handle != 0x0039 or 0x0037 not in packets:
            continue

        counter = packets[0x003C]
        challenge = packets[0x0034]
        command = packets[0x0037]
        response = packets[0x0039]

        ctr = (int.from_bytes(counter, "little") + 1) & 0xFFFF

        opcode = command[0] ^ response[0]
        pre = bytes([opcode]) + ctr.to_bytes(2, "little") + challenge

        derived = bytearray()
        derived.extend(response[:1])
        derived.extend(a ^ b for a, b in zip(command[1:3], pre[1:3]))
        derived.extend(a ^ b for a, b in zip(command[3:7], challenge))
        derived.extend(a ^ b for a, b in zip(command[7:11], crc(pre)))

        keys_found.append(bytes(derived))
        max_ctr = max(max_ctr, ctr)

    return keys_found[0], max_ctr + 1

def notify(cmd):
    global COUNTER

    args = cmd.split(" ")

    challenge = bytes.fromhex(args[2])
    pre = bytes([0x01]) + COUNTER.to_bytes(2, "little") + challenge
    data = pre + crc(pre)
    frame = bytes(a ^ b for a, b in zip(data, KEY))

    COUNTER += 1

    return f"WRITE 0x0037 {frame.hex()}"

def manage_command(command: str):
    print(f"Recv command: {command}")

    if command.startswith("NOTIFY"):
        return notify(command)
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

f = open("capture.txt","r")
capture = f.read()
f.close()
KEY, COUNTER = derive_key(capture)
print(f"key={KEY.hex()} counter={COUNTER}", file=sys.stderr, flush=True)

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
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
