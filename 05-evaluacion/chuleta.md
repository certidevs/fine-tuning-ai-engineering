# Chuleta del módulo 05

La sintaxis que pesa en el módulo, en tabla. La explicación de cada cosa está
en la lección del curso.

## Leer los ficheros del curso

| Cosa | Cómo se escribe |
|---|---|
| Un JSONL entero | `[json.loads(l) for l in texto.splitlines() if l.strip()]` |
| Solo el mensaje del cliente | `fila["prompt"][-1]["content"]` |
| La respuesta correcta | `fila["completion"][-1]["content"]` |
| Un JSON con su huella | `json.loads(ruta.read_text(encoding="utf-8"))` |
| Que falte un fichero y decirlo | `if not ruta.exists(): sys.exit("Falta ...")` |

## Normalizar lo que dice el modelo

| Cosa | Cómo se escribe |
|---|---|
| Sin espacios de más | `" ".join(texto.lower().split())` |
| Quitar los signos del final | `valor.strip(" .,:;!¿?\n\t")` |
| Lo que no es ninguna categoría | `"ninguna"` |
| Comparación exacta | `dicha == real` |
| Comparación por contener (sondas) | `esperado in texto` |

## Contar y cruzar

| Cosa | Cómo se escribe |
|---|---|
| Contar por valor | `Counter(dichas)` |
| Contar de un solo valor | `Counter(...)[valor]` |
| Faltas de una categoría | `sum(f["real"] == categoria for f in fallos)` |
| La ventaja por mensaje | `[(ahora == real) - (antes == real) for ...]` |
| Cruzar dos listas | `zip(reales, dichas)` |
| Una fila por cada caso | `for posicion, caso in enumerate(casos)` |

## Medir sin engañarse

| Cosa | Cómo se escribe |
|---|---|
| Azar que se repite | `azar = random.Random(42)` |
| Muestras con reemplazo | `azar.choices(ventaja, k=len(ventaja))` |
| Muchísimas muestras | `sorted(sum(...) for _ in range(10_000))` |
| El corte del 95 % | `muestras[250]` y `muestras[-250]` |
| La mediana de tres pasadas | `statistics.median(valores)` |
| Quedarse con la pasada típica | `min(pasadas, key=lambda p: abs(p["aciertos"] - mediana))` |

## Huellas y reproducibilidad

| Cosa | Cómo se escribe |
|---|---|
| SHA-256 de un fichero | `hashlib.sha256(ruta.read_bytes()).hexdigest()` |
| Trozo corto para el informe | `huella[:12]` |
| Guardar un JSON con dos decimales | `json.dumps(datos, ensure_ascii=False, indent=2)` |
| Revisión del modelo en caché | `Path(try_to_load_from_cache(MODELO, "config.json")).parent.name` |
| El adaptador y su base | `PeftModel.from_pretrained(modelo, "salida/ajuste-v1")` |
| Apagar el adaptador sin perderlo | `with modelo.disable_adapter():` |
| Memoria que ocupa | `modelo.get_memory_footprint() / 1024**2` |

## El informe

| Cosa | Cómo se escribe |
|---|---|
| Una fila de tabla | `f"| {nombre:<12} | {aciertos:>8} |"` |
| Separador de la tabla | `"|---|" * columnas` |
| Cumple o no | `'sí' if cumple else 'no'` |
| La decisión | `"publicar" if all(cumples) else "no publicar todavía"` |
| Escribir el fichero | `ruta.write_text("\n".join(lineas) + "\n", encoding="utf-8")` |
| Romper una respuesta a propósito | `rotas[indice] = ""` |