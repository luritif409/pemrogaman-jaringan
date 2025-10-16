import socket

# konfigurasi server
HOST = '127.0.0.1'  # alamat lokal (localhost)
PORT = 65432        # port server

# buat socket TCP
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.bind((HOST, PORT))
server_socket.listen()

print(f"Server berjalan di {HOST}:{PORT}")
conn, addr = server_socket.accept()
print(f"Terhubung dari {addr}")

# terima pesan dari client
data = conn.recv(1024).decode('utf-8')
print(f"Pesan dari client: {data}")

# balas ke client
conn.sendall("Pesan diterima oleh server".encode('utf-8'))

# tutup koneksi
conn.close()
server_socket.close()
