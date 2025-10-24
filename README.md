# PFO 3 — Rediseño como Sistema Distribuido (Cliente-Servidor)

Este repositorio contiene mi entrega correspondiente al trabajo PFO 3.
Aquí incluyo la implementación en Python del servidor y cliente, el test de humo
y el diagrama de arquitectura.

Clonar el repositorio

```powershell
git clone https://github.com/danielaHomobono/pfo3-distributed-system.git
cd pfo3-distributed-system
```

Contenido

- `server.py` — servidor TCP que recibe tareas en formato JSON y las reparte a un
  pool de workers (ThreadPoolExecutor).
- `client.py` — cliente que envía tareas y espera la respuesta.
- `tests/integration_test.py` — prueba mínima que arranca el servidor y valida el flujo.
- `diagrams/Arquitectura.png` — diagrama de arquitectura.
- `requirements.txt` — dependencias opcionales (integración con RabbitMQ/Postgres/S3).

Cómo ejecutar (modo local)

1) Abrir terminal y arrancar el servidor:

```powershell
cd "C:\Users\Daniela\Desktop\PFO 3 Rediseño como Sistema Distribuido"
python .\server.py
```

2) En otra terminal enviar una tarea de prueba con el cliente:

```powershell
python .\client.py "mensaje de ejemplo"
```

3) Para ejecutar la prueba de integración (arranca servidor y cliente automáticamente):

```powershell
python .\tests\integration_test.py
```

Formato de mensajes (JSON)

Petición:

```json
{"task_id": "<uuid>", "payload": "<texto o datos serializables>"}
```

Respuesta:

```json
{"task_id": "<uuid>", "status": "ok|error", "output": "<resultado>"}
```

Diagrama

![Diagrama de arquitectura](diagrams/Arquitectura.png)

