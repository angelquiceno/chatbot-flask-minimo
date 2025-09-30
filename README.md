# Chatbot Flask (mínimo viable)

Proyecto **desde cero** para respaldar el ítem de CV: *"Chatbot con Flask y consumo de APIs (requests) con pruebas en pytest"*.

## Qué demuestra
- **Flask**: endpoint `/chat` que recibe JSON `{ "message": "..." }`.
- **Consumo de API externa**: usa `requests` contra `https://api.adviceslip.com/advice`.
- **Testing con pytest**: tests del endpoint y del consumo externo con `requests-mock`.
- **Estructura mínima y clara**.

## Requisitos
- Python 3.10+
- pip

## Instalación y ejecución (local)
```bash
python -m venv .venv
source .venv/bin/activate  # En Windows: .venv\Scripts\activate
pip install -r requirements.txt
python app.py
```
Prueba en otra terminal:
```bash
curl -X POST http://127.0.0.1:5000/chat -H "Content-Type: application/json" -d '{"message": "hola"}'
```

Salud de la app:
```bash
curl http://127.0.0.1:5000/health
```

## Tests
```bash
pytest -q
```

## Notas
- Si la API externa falla, el endpoint devuelve un mensaje de respaldo sin romper la app.
- Este proyecto es **mínimo** a propósito; puedes ampliarlo con logging, persistencia (SQLite), Docker y CI/CD.