# Chuleta del módulo 04

La sintaxis que pesa en el módulo, en tabla. Los nombres exactos de cada
parámetro cambian entre proveedores: la lección 01 los mira en el propio SDK.

## Mirar qué admite un SDK

| Cosa | Cómo se escribe |
|---|---|
| Parámetros de un método | `inspect.signature(objeto.metodo).parameters` |
| Nombres de esos parámetros | `", ".join(parametros)` |
| Campos de un modelo de datos | `types.CreateTuningJobConfig.model_fields` |
| ¿Existe este parámetro? | `nombre in parametros` |
| Envolver texto en párrafos | `textwrap.fill(texto, 90)` |

## Subir el fichero y lanzar el trabajo

| Cosa | Cómo se escribe |
|---|---|
| Cliente del servicio | `Together(api_key=..., base_url=...)` |
| Subir para ajustar | `cliente.files.upload(file=..., purpose="fine-tune", check=True)` |
| Ver si subió | `cliente.files.retrieve(fichero.id).processing_status` |
| Crear el trabajo | `cliente.fine_tuning.create(training_file=..., validation_file=..., model=..., n_epochs=..., suffix=...)` |
| Ver el estado | `cliente.fine_tuning.retrieve(trabajo.id).status` |
| Ver los eventos | `cliente.fine_tuning.list_events(trabajo.id).data` |
| Ver las pérdidas | `cliente.fine_tuning.list_metrics(trabajo.id).metrics` |
| Ver los puntos guardados | `cliente.fine_tuning.list_checkpoints(trabajo.id)` |
| Bajar un punto | `cliente.fine_tuning.content(ft_id=..., checkpoint="adapter", checkpoint_step=70)` |
| Pararlo | `cliente.fine_tuning.cancel(trabajo.id)` |
| La lista de trabajos | `cliente.fine_tuning.list().data` |

## Formato que admite el servicio

| Cosa | Cómo se escribe |
|---|---|
| Una línea del fichero | `json.dumps({"messages": prompt + completion}, ensure_ascii=False)` |
| Leer un JSONL | `[json.loads(linea) for linea in texto.splitlines() if linea]` |
| Detectar una línea rota | `except json.JSONDecodeError:` |
| Comprobación local del SDK | `check_file("fichero.jsonl")` |
| Salir con código de error | `sys.exit(1 if problemas else 0)` |

## Seguir el trabajo

| Cosa | Cómo se escribe |
|---|---|
| Medir el paso | `time.monotonic()` |
| Estados que acaban | `("completed", "error", "cancelled")` |
| No repetir un trabajo | huella de los datos y los ajustes en el `suffix` |
| Huella estable de los ajustes | `json.dumps(ajustes, sort_keys=True).encode()` |
| Huella corta | `hashlib.sha256(datos + ajustes).hexdigest()[:8]` |

## Dinero

| Cosa | Cómo se escribe |
|---|---|
| Tokens de una época | contar con `tokenizador.apply_chat_template(mensajes, return_dict=True)` |
| Tokens de un trabajo | `epocas * por_epoca + evaluaciones * por_evaluacion` |
| Coste por millón | `tokens * precio / 1e6` |
| Mínimo facturable | `max(minimo, tokens * precio_entrenar / 1e6)` |
| Uso de un año | `mensajes_dia * 365 * (entrada * precio_entrada + salida * precio_salida) / 1e6` |
| Guardar un modelo | `almacen_mes * 12` |
| Una máquina reservada | `hora * 24 * 365` |
| Minutos facturados | `ventanas_dia * 5` (cada ventana es de 5 minutos) |
| Separador de miles | `f"{valor:,.2f}".replace(",", " ")` |