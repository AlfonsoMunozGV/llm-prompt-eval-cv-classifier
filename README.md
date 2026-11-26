# Laboratorio 6 - Benchmark de clasificación de CV

Benchmark en Python para comparar los modelos `fast` y `smart` con dos versiones de prompt (`prompt_v1` y `prompt_v2`). Evalúa los conjuntos `dev` y `holdout`, repite cada prueba cinco veces y muestra accuracy, latencia y errores.

## Requisitos

- Python 3.10 o superior.
- Una clave de API y acceso al servicio de modelos utilizado en el curso.

## Instalación y ejecución

Desde la carpeta raíz del proyecto, ejecuta en PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Crea un archivo `.env` en la raíz con la configuración del servicio:

```dotenv
OPENAI_API_KEY=your_api_key_here
OPENAI_BASE_URL=<<OPENAI_BASE_UR>>

FAST_MODEL=gpt-4o-mini
SMART_MODEL=gpt-4o
```

Ejecuta el benchmark real:

```powershell
python main.py
```

Para ejecutar la prueba con el modelo falso y comprobar el funcionamiento sin llamar a la API:

```powershell
python main.py --fake
```

El programa muestra una tabla con los resultados y detalla los errores encontrados en el conjunto hold-out.

## Añadir una versión de prompt

1. Crea un archivo `.txt` dentro de `prompts/`, por ejemplo `prompt_v3.txt`.
2. Escribe el nuevo prompt utilizando `{cv}` para el currículum y `{format_instructions}` para las instrucciones de formato.
3. Añade el nombre del archivo a la lista de `load_prompts()` en `main.py`.

## Añadir un modelo

1. Abre `create_models()` en `main.py`.
2. Añade una nueva entrada al diccionario de modelos utilizando `ChatOpenAI`, indicando el identificador del modelo y la configuración necesaria.
3. Si el servicio utiliza una variable de entorno para ese modelo, añádela también al archivo `.env`.

El bucle principal evaluará automáticamente el nuevo modelo con todas las versiones de prompt y ambos conjuntos de datos.