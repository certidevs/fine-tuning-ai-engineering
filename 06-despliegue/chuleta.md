# Chuleta del módulo 06

La sintaxis que pesa en el módulo, en tabla. La explicación de cada cosa está
en la lección del curso.

## Cuantizar

| Cosa | Cómo se escribe |
|---|---|
| Cuántos valores hay por peso | `2**bits - 1` |
| Tamaño del escalón | `(max(pesos) - min(pesos)) / escalones` |
| El índice de un peso | `round((peso - minimo) / paso)` |
| El peso recuperado | `minimo + indice * paso` |
| El error de un peso | `abs(peso - recuperado)` |
| Cuantizar al cargar | `BitsAndBytesConfig(load_in_4bit=True, bnb_4bit_quant_type="nf4", bnb_4bit_compute_dtype=torch.float32)` |
| Otra cuantización | `TorchAoConfig(Int8WeightOnlyConfig())` |
| Elegir la precisión | `dtype=torch.float32` o `dtype=torch.bfloat16` |
| Cargar en la CPU | `from_pretrained(NOMBRE, device_map="cpu", ...)` |
| Cuánto ocupa de verdad | guardar el `state_dict` en un `io.BytesIO()` y mirar `.tell()` |

## Fundir el adaptador

| Cosa | Cómo se escribe |
|---|---|
| Fusionar y quitar el adaptador | `fusionado = modelo.merge_and_unload()` |
| Guardar en otro formato | `fusionado.to(torch.bfloat16).save_pretrained(destino)` |
| Guardar el tokenizador junto | `tokenizador.save_pretrained(destino)` |
| Volver a leer de disco | `AutoModelForCausalLM.from_pretrained(destino, dtype=torch.float32)` |
| Cuánto pesa un fichero | `ruta.stat().st_size / 1e6` |
| Pesar varios en orden | `for fichero in sorted(carpeta.iterdir())` |

## Servir

| Cosa | Cómo se escribe |
|---|---|
| Servicio con arranque | `app = FastAPI(lifespan=arranque)` |
| Cargar el modelo una sola vez | `@asynccontextmanager async def arranque(app): ... yield` |
| Guardar el modelo cargado | un diccionario `estado = {}` que llena el arranque |
| Una ruta que responde | `@app.get("/salud")` |
| Un cuerpo tipado | `class Peticion(BaseModel): texto: str = Field(min_length=1, max_length=2000)` |
| Rechazar la entrada | `raise HTTPException(422, ...)` lo pone FastAPI solo |
| Responder fuera de la lista | `raise HTTPException(502, ...)` |
| Poner la versión en la cabecera | `@app.middleware("http")` y `respuesta.headers["X-Version-Modelo"] = ...` |
| No pisar el modelo entre peticiones | `with cerrojo, torch.inference_mode():` |
| Arrancarlo | `uvicorn servidor:app --app-dir <carpeta> --port 8321` |
| Pedirle | `httpx.post(url, json={"texto": texto}, timeout=600)` |
| Leer la cabecera | `respuesta.headers["X-Version-Modelo"]` |

## Vigilar y reentrenar

| Cosa | Cómo se escribe |
|---|---|
| Un mensaje nuevo con su etiqueta | `{"categoria": ..., "mensaje": ...}` en un CSV |
| Leer el CSV como ejemplos | `csv.DictReader(fichero)` |
| Barajar siempre igual | `random.Random(7).shuffle(filas)` |
| La muestra de la semana | `de_siempre[:20 - len(nuevas)] + nuevas` |
| Cuántos falló | `len(muestra) - len(fallos(modelo, muestra))` |
| El aviso | `"  <- avisa" if bien < 18 else ""` |
| Un adaptador nuevo junto al viejo | `modelo.load_adapter(carpeta, adapter_name="anterior")` |
| Cambiar de adaptador | `modelo.set_adapter("anterior")` |
| Medir sin adaptador | `with modelo.disable_adapter():` |

## Publicar

| Cosa | Cómo se escribe |
|---|---|
| Leer la configuración | `json.loads((AQUI / "produccion.json").read_text(encoding="utf-8"))` |
| Ruta relativa a la lección | `ruta if ruta.is_absolute() else AQUI / ruta` |
| Comprobar una huella | `hashlib.sha256(ruta.read_bytes()).hexdigest() == guardada` |
| Los campos que llevan | `faltan = [c for c in campos if c not in ficha]` |
| Añadir un campo a la ficha | `ficha["licencia"] = ...` y volver a escribir el JSON |
| El mínimo que apaga | `minimo = config["minimo_aciertos"] * len(prueba)` |
| Las fechas, sin depender del reloj | `date.fromisoformat(config["publicado"])` |
| Veredicto | `"Se puede publicar." if all(resultados) else "Todavía no se publica."` |
| Una fila de veredicto | `print(f"{'OK' if bien else 'FALLA':<6}{nombre:<14}{detalle}")` |