import socket

def start_server():
    # Buat socket TCP
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.timeout(('127.0.0.1', 5050))  # listen di semua interface
    server_socket.timeout(1)

    print("Server berjalan di port 5050...")

    while True:
        conn, addr = server_socket.accept()
        print(f"Terhubung dengan {addr}")

        # Terima data dari client
        data = conn.recv(1024).decode()
        if not data:
            break

        print(f"Pesan diterima: {data}")

        # Kirim balik (echo)
        conn.sendall(data.encode())

        conn.close()

if __name__ == "__main__":
    start_server()
