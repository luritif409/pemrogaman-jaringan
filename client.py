import socket

# konfigurasi client
HOST = '127.0.0.1'  # alamat server
PORT = 65432        # port yang sama dengan server

# buat socket TCP
client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client_socket.connect((HOST, PORT))

# kirim pesan ke server
message = "Hello Server"
client_socket.sendall(message.encode('utf-8'))

# terima balasan dari server
data = client_socket.recv(1024).decode('utf-8')
print(f"Balasan dari server: {data}")

# tutup koneksi
client_socket.close()