# Chat con Sockets en Python

Este proyecto implementa un **chat simple cliente-servidor** utilizando la librería estándar `socket` de Python.  
Permite que múltiples usuarios se conecten a un servidor y se comuniquen entre sí en tiempo real mediante mensajes de texto.  
El servidor maneja varias conexiones simultáneamente sin usar librerías externas, y los clientes pueden enviar y recibir mensajes al mismo tiempo gracias a `threading`.

---

## Cómo usarlo

1. **Ejecutar el servidor**

   Abre una terminal en la carpeta del proyecto y ejecuta:
   ```bash
   python server.py
   
2. **Ejecutar el cliente**

   En otra terminal (o varias, si querés varios usuarios), ejecuta:
   ```bash
   python client.py

3. **Salir del chat**

   En el cliente, para desconectarte del servidor de forma segura, escribí:
   ```bash
   /salir
