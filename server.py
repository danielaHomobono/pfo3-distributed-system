#!/usr/bin/env python3
"""Servidor TCP que recibe tareas (JSON) y las distribuye a un pool de workers."""
import socket
import threading
import json
import time
from concurrent.futures import ThreadPoolExecutor

HOST = '0.0.0.0'
PORT = 5000
MAX_WORKERS = 4

# Pool de workers que procesan las tareas
executor = ThreadPoolExecutor(max_workers=MAX_WORKERS)

def process_task(task):
    #Función que simula procesamiento de una tarea.

    print(f"[worker] Procesando tarea {task.get('task_id')}")
    time.sleep(1)
    output = f"Procesado: {task.get('payload')!s}"
    return {'task_id': task.get('task_id'), 'status': 'ok', 'output': output}

def handle_client(conn, addr):
    """Maneja la conexión de un cliente: recibe JSON, lo envía al pool y responde."""
    try:
        data = b''
        # Leemos hasta que el cliente cierre la conexión
        while True:
            chunk = conn.recv(4096)
            if not chunk:
                break
            data += chunk
        if not data:
            return
        task = json.loads(data.decode('utf-8'))

        # Enviamos la tarea al pool de workers
        future = executor.submit(process_task, task)
        result = future.result()

        # Enviamos el resultado al cliente
        conn.sendall(json.dumps(result).encode('utf-8'))
    except Exception as e:
        # En caso de error tratamos de informar al cliente
        err = {'status': 'error', 'message': str(e)}
        try:
            conn.sendall(json.dumps(err).encode('utf-8'))
        except Exception:
            pass
    finally:
        try:
            conn.close()
        except Exception:
            pass

def serve_forever():
    """Bucle principal del servidor: acepta conexiones y lanza hilos manejadores."""
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        s.bind((HOST, PORT))
        s.listen()
        print(f"[server] Escuchando en {HOST}:{PORT} (workers={MAX_WORKERS})")
        while True:
            conn, addr = s.accept()
            print(f"[server] Conexión entrante desde {addr}")
            t = threading.Thread(target=handle_client, args=(conn, addr), daemon=True)
            t.start()

if __name__ == '__main__':
    serve_forever()
