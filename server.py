import socket
import threading
import time

# Configuration
HOST = 'localhost'
PORT = 12345
ENABLE_DELAY = True  # Toggle this to test Activity 6 (Latency)


def handle_client(client_socket, addr):
    """Handles communication with a single client."""
    print(f"[NEW CONNECTION] Connected with {addr}")
    try:
        # Activity 3: Receive message from the client
        client_message = client_socket.recv(1024).decode()
        if client_message:
            print(f"[{addr}] Received: {client_message}")

            # Activity 6: Simulate network latency/waiting time
            if ENABLE_DELAY:
                print(f"[{addr}] Delaying response for 5 seconds...")
                time.sleep(5)

            # Activity 3: Send reply back to the client
            reply = f"Server received your message: '{client_message}'"
            client_socket.send(reply.encode())

    except ConnectionResetError:
        print(f"[{addr}] Connection forcibly closed by client.")
    finally:
        client_socket.close()
        print(f"[DISCONNECTED] Connection with {addr} closed.")


def start_server():
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.bind((HOST, PORT))
    server_socket.listen()
    print("Server is running. Waiting for connections...")

    try:
        while True:
            # Activity 4: Accept and spawn threads for multiple clients
            client_socket, addr = server_socket.accept()
            client_thread = threading.Thread(target=handle_client, args=(client_socket, addr))
            client_thread.start()
            print(f"[ACTIVE CONNECTIONS] {threading.active_count() - 1}")
    except KeyboardInterrupt:
        print("\nShutting down server.")
    finally:
        server_socket.close()


if __name__ == "__main__":
    start_server()