import socket

HOST = '127.0.0.1'  # Standard loopback interface address (localhost)
PORT = 65432        # Port to listen on (non-privileged ports are > 1023)

try:
    # Create a socket object using a 'with' statement for automatic closing
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind((HOST, PORT))
        s.listen()
        print(f"Server listening on {HOST}:{PORT}")
        conn, addr = s.accept()
        with conn:
            print(f"Connected by {addr}")
            message = "Hello from server!"
            conn.sendall(message.encode('utf-8'))
            print("Message sent to client.")
except ConnectionRefusedError:
    print("Error: Connection refused. Ensure the client is running.")
except Exception as e:
    print(f"An error occurred: {e}")

import socket

HOST = '127.0.0.1'
PORT = 65432

try:
    # Create a socket object using a 'with' statement
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.connect((HOST, PORT))
        data = s.recv(1024)
        print(f"Received message from server: {data.decode('utf-8')}")
except ConnectionRefusedError:
    print("Error: Connection refused. Ensure the server is running and the port is correct.")
except Exception as e:
    print(f"An error occurred: {e}")