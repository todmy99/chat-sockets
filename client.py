import socket
import threading
import time
import sys

def recibir_mensajes(sock):
    while True:
        try:
            data = sock.recv(1024)
            if not data:
                print("Servidor desconectado")
                break
            print(data.decode())
        except:
            break

socket_cliente = socket.socket()
intentos = 0
max_intentos = 3

while intentos < max_intentos:
    try:
        socket_cliente.connect(('127.0.0.1', 12345))
        print("Conectado al servidor ✅")
        break
    except ConnectionRefusedError:
        intentos += 1
        print(f"Intento {intentos}/{max_intentos} fallido. Reintentando en 3 segundos...")
        time.sleep(3)
else:
    print("No se pudo conectar al servidor después de 3 intentos. Cerrando cliente.")
    socket_cliente.close()
    sys.exit()

#creamos un thread que recibe mensajes
threading.Thread(target=recibir_mensajes, args = (socket_cliente,), daemon=True).start()

nombre = input("Tu nombre: ")
socket_cliente.send(nombre.encode())  #enviamos al servidor al conectarnos

#bucle principal para enviar mensajes
while True:
    mensaje = input()
    if mensaje.lower() == "/salir":
        socket_cliente.close()
        print("te has desconectado")
        break
    socket_cliente.send(mensaje.encode())