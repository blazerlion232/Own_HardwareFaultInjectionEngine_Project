import socket

HOST = "127.0.0.1"
PORT = 1234

def connect_to_renode():
    connection = socket.create_connection(
        (HOST, PORT),
        timeout = 5
    )
    print("Connected!")
    return connection

def send_command(connection, command):
    connection.sendall(
        (command + "\n").encode("utf-8")
    )
    response = connection.recv(4096)
    return response.decode("utf-8", errors="replace")

if __name__ == "__main__":
    renode = connect_to_renode()
    response = send_command(renode, 'log "Hello from Python"')
    renode.close()


# in terminal run: renode -P 1234 