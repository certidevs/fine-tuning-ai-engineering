# Chuleta del módulo 02

La sintaxis que pesa en el módulo, en tabla. La explicación de cada cosa está
en la lección del curso.

## Escribir y leer ficheros

| Cosa | Cómo se escribe |
|---|---|
| Escribir una línea JSONL | `fichero.write(json.dumps(fila, ensure_ascii=False) + "\n")` |
| Leer un JSONL entero | `[json.loads(linea) for linea in texto.splitlines() if linea.strip()]` |
| Leer un CSV | `list(csv.DictReader(fichero))` |
| Escribir un CSV | `csv.DictWriter(fichero, fieldnames=campos)` y `writerow` |
| Leer un JSON | `json.load(fichero)` |
| Escribir texto o JSON | `Path(ruta).write_text(texto, encoding="utf-8")` |
| Hash de un fichero | `hashlib.sha256(Path(ruta).read_bytes()).hexdigest()` |

## Normalizar y limpiar texto

| Cosa | Cómo se escribe |
|---|---|
| Normalizar para comparar | `" ".join(unicodedata.normalize("NFKC", texto).casefold().split())` |
| Buscar un patrón | `re.compile(patron, re.IGNORECASE)` y `patron.sub(reemplazar, texto)` |
| Conservar la mayúscula original | devolver `group(1)` tal cual, o su versión en mayúsculas |
| Espacios dobles a uno | `re.sub(r" +", " ", texto)` |

## Entorno y pruebas

| Cosa | Cómo se escribe |
|---|---|
| Cargar la clave del `.env` | `load_dotenv()` y `os.environ["OPENAI_API_KEY"]` |
| Silenciar barras de descarga | `os.environ["HF_HUB_DISABLE_PROGRESS_BARS"] = "1"` |
| Carpeta temporal que se limpia sola | `with tempfile.TemporaryDirectory() as temporal:` |
| Copiar una carpeta entera | `shutil.copytree(origen, destino)` |
| Ejecutar otro script y leer su salida | `subprocess.run([...], capture_output=True, text=True, check=False)` |
| Semilla fija para selections | `rng = np.random.default_rng(41)` |