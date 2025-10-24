"""Prueba de integración mínima: arranca el servidor en un hilo y hace una petición con el cliente."""
import threading
import time
import os
import sys

# Añadimos el directorio padre al path para poder importar server/client
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))


def run_server():

    from server import serve_forever
    serve_forever()


if __name__ == '__main__':
    t = threading.Thread(target=run_server, daemon=True)
    t.start()

    time.sleep(0.5)

    from client import send_task

    print('Enviando tarea de prueba...')
    res = send_task('mensaje de prueba')
    print('Respuesta recibida:', res)
    assert res.get('status') == 'ok', 'El servidor no devolvió status ok'
    print('INTEGRATION TEST: OK')
