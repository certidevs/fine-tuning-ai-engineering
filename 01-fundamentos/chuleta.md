# Chuleta del módulo 01

La sintaxis que pesa en el módulo, en tabla. La explicación de cada cosa está
en la lección del curso.

## Comparar etiquetas

| Cosa | Cómo se escribe |
|---|---|
| Quitar espacios exteriores | `texto.strip()` |
| Sin distinguir mayúsculas | `texto.casefold()` |
| Separar la tilde del carácter | `unicodedata.normalize("NFD", texto)` |
| Tirar los signos diacríticos | `"".join(c for c in base if unicodedata.category(c) != "Mn")` |
| Comparación estricta | `salida.strip().lower() == categoria` |
| Comparación laxa (tramposa) | `categoria in salida.lower()` |

La laxa acepta frases que niegan la categoría. Antes de usarla como recompensa,
pruébala con respuestas correctas, incorrectas y tramposas.

## Leer y contar datos

| Cosa | Cómo se escribe |
|---|---|
| Leer un CSV como diccionarios | `list(csv.DictReader(fichero))` |
| Contar por categoría | `Counter(fila["categoria"] for fila in mensajes)` |
| Separar por identificador | `[f for f in mensajes if int(f["mensaje_id"]) <= 30]` |
| Abrir con codificación | `open(ruta, encoding="utf-8")` |

## Calcular costes

| Cosa | Cómo se escribe |
|---|---|
| Coste de una petición | `tokens_entrada * precio_entrada / 1_000_000` |
| Coste anual | `por_peticion * peticiones_dia * 365` |
| Ahorro bruto | `(coste_largo - coste_corto) * peticiones_dia * 365` |
| Miles con punto | `f"{valor:,.2f}"` y luego cambiar `.` por `,` con `str.translate` |
| Cargar la tarifa | `json.load(fichero)["modelo"]` |

## Escribir JSON y argumentos

| Cosa | Cómo se escribe |
|---|---|
| Objeto a texto con tildes | `json.dumps(objeto, ensure_ascii=False, indent=2)` |
| Texto a objeto | `json.loads(texto)` |
| Un objeto por línea (JSONL) | `json.dumps(objeto) + "\n"` en cada vuelta |
| Leer el modo por consola | `sys.argv[1]` y comparaciones `if modo == "casos":` |
| Ruta relativa al fichero | `Path(__file__).resolve().parents[2] / "datos"` |