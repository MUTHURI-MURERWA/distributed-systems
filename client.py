import socket


def run_client():
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    # Activity 5: Fault tolerance (Catching connection errors)
    try:
        client_socket.connect(('localhost', 12345))
        print("Successfully connected to the server.")

        # Activity 3: Two-way communication
        user_message = input("Enter message to send to server: ")
        client_socket.send(user_message.encode())

        # Receive response (This will hang/block if server is delaying)
        server_reply = client_socket.recv(1024).decode()
        print(f"Server Reply: {server_reply}")

    except ConnectionRefusedError:
        print("Error: Could not connect to the server. Is it running? [Activity 5]")
    except ConnectionResetError:
        print("Error: The server closed the connection unexpectedly.")
    finally:
        client_socket.close()
        print("Connection closed.")


if __name__ == "__main__":
    run_client()