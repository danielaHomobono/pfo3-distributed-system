#!/usr/bin/env python3
"""Cliente sencillo que envía tareas al servidor y recibe resultados."""
import socket
import json
import uuid
import sys

HOST = '127.0.0.1'
PORT = 5000

def send_task(payload, host=HOST, port=PORT, timeout=5):
    """Envía una tarea al servidor y devuelve el resultado (bloqueante).

    payload: cualquier dato serializable por JSON (acá uso str normalmente)
    Devuelve: dict con la respuesta del servidor.
    """
    task = {'task_id': str(uuid.uuid4()), 'payload': payload}
    data = json.dumps(task).encode('utf-8')
    with socket.create_connection((host, port), timeout=timeout) as s:
        s.sendall(data)

        try:
            s.shutdown(socket.SHUT_WR)
        except OSError:
            pass
        # Leemos hasta EOF
        resp_parts = []
        while True:
            try:
                chunk = s.recv(4096)
                if not chunk:
                    break
                resp_parts.append(chunk)
            except socket.error:
                break
        resp = b''.join(resp_parts)
    return json.loads(resp.decode('utf-8'))

def main():
    payload = ' '.join(sys.argv[1:]) or 'hola mundo'
    try:
        result = send_task(payload)
        print("Resultado recibido:", result)
    except Exception as e:
        print(f"Error: {e}")

if __name__ == '__main__':
    main()
