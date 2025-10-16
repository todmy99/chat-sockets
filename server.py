import socket
import select

socket_server = socket.socket() #creo el socket
socket_server.bind(('127.0.0.1', 12345)) #lo asocio a una direccion y un puerto
socket_server.listen()
sockets_list = [socket_server]

clientes = {}  #clave: socket, valor: nombre

while True:
    read_sockets, _, _ = select.select(sockets_list, [],[])
    for sock in read_sockets:
        if sock == socket_server:
            conn, addr = socket_server.accept()
            nombre = conn.recv(1024).decode() #recibir el nombre del cliente
            clientes[conn] = nombre
            sockets_list.append(conn)
            print(f"Conectado con: {addr} - Nombre: {nombre}")
        else:
            try:
                data = sock.recv(1024)
                if data:
                    nombre = clientes[sock]  #obtenemos el nombre del cliente
                    mensaje = f"[{nombre}]: {data.decode()}"
                    for client_socket in sockets_list:
                        if client_socket != socket_server and client_socket != sock:
                            client_socket.send(mensaje.encode())
                else:
                    #el cliente cerró la conexión sin errores
                    sockets_list.remove(sock)
                    nombre = clientes.pop(sock)
                    sock.close()
                    print(f"{nombre} se ha desconectado (cerró la conexión)")

            except:
                sockets_list.remove(sock)
                nombre = clientes.pop(sock)
                sock.close()
                print(f"{nombre} se ha desconectado")