import socket
import threading
import time

# Activity 3: Shared Resource and Lock setup
shared_counter = 0
counter_lock = threading.Lock()


def handle_client(client_socket, client_address):
    global shared_counter

    try:
        request = client_socket.recv(1024)

        # --- CRITICAL SECTION ---
        # The 'with' statement automatically acquires the lock and releases it when done.
        with counter_lock:
            print(f"\n[LOCK] Thread {threading.current_thread().ident} acquired the lock.")

            # Read-Modify-Write sequence
            current_value = shared_counter
            time.sleep(0.5)  # Simulating a small delay to mimic real data processing
            shared_counter = current_value + 1

            print(f"[COUNTER] Incremented by Thread {threading.current_thread().ident}. New Value = {shared_counter}")
            print(f"[LOCK] Thread {threading.current_thread().ident} releasing the lock.")
        # ------------------------

        # Send the current counter value back to the client
        response_msg = f"Hello from server! Total visits today: {shared_counter}"
        client_socket.send(response_msg.encode())

    except Exception as e:
        print(f"Error: {e}")
    finally:
        client_socket.close()


server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(('localhost', 0))
server.listen(5)

assigned_port = server.getsockname()[1]
print("==========================================================")
print(f"🚀 SERVER IS LIVE! Running on PORT: {assigned_port}")
print("Shared counter initialized to 0. Waiting for connections...")
print("==========================================================\n")

while True:
    client_sock, addr = server.accept()
    client_thread = threading.Thread(target=handle_client, args=(client_sock, addr))
    client_thread.start()