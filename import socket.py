import socket

def start_client():
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client_socket.connect(('127.0.0.1', 5050))  # koneksi ke server lokal

    # Kirim pesan
    message = "Tes Koneksi"
    client_socket.sendall(message.encode())

    # Terima balikan dari server
    data = client_socket.recv(1024).decode()
    print(f"Hasil balikan dari server: {data}")

    client_socket.close()

if __name__ == "__main__":
    start_client()
import socket

def start_client():
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    try:
        # Timeout 3 detik saat connect
        client_socket.settimeout(3)
        client_socket.connect(('127.0.0.1', 5050))

        # Kirim pesan
        message = "Tes Koneksi"
        client_socket.sendall(message.encode())

        # Timeout 2 detik saat membaca data
        client_socket.settimeout(2)
        try:
            data = client_socket.recv(1024).decode()
            print(f"Hasil balikan dari server: {data}")
        except socket.timeout:
            print("Koneksi timeout!")

    except socket.timeout:
        print("Koneksi timeout!")
    finally:
        client_socket.close()

if __name__ == "__main__":
    start_client()
