# fine-tuning-ai-engineering

Código, datos y prácticas del curso **Fine-tuning de modelos de lenguaje** de
[CertiDevs](https://certidevs.com/itinerarios/ai-engineering/), uno de los
repositorios que acompañan al itinerario de AI Engineering.

Aquí está el material de trabajo del curso: los scripts y los cuadernos de cada
lección, ejecutables de principio a fin con los datos de Brújula, y algún extra
para practicar. **No sustituye al curso**: las explicaciones, las capturas y
los retos evaluables están en el campus.

## Cómo empezar

Necesitas [uv](https://docs.astral.sh/uv/) y [VS Code](https://code.visualstudio.com/)
con las extensiones de Python y Jupyter. Desde esta carpeta:

```bash
# Crea el entorno y baja Python y las bibliotecas
uv sync

# Descarga y descomprime los datos de Brújula en datos/
uv run python datos/descargar.py

# Prepara el conjunto de entrenamiento que usan los módulos 02 a 06
uv run python 02-datos/04-preparar-conjunto/preparar.py
```

Abre la carpeta en VS Code y elige el entorno del proyecto en tus cuadernos
(*Select Kernel*). Los datos no se suben al repositorio: se descargan, porque
son grandes y siempre salen iguales.

Los módulos 03, 05 y 06 trabajan con el adaptador que entrena
`03-lora/04-primer-ajuste/ajustar.py`. Es gratis, pero descarga el modelo y
tarda en la CPU, así que ejecútalo una vez y déjalo en su sitio.

Varios ejemplos llaman a una API de pago. Si vas a ejecutarlos, copia
`.env.example` como `.env` y pon tu clave en `OPENAI_API_KEY`. El `.env` nunca
se sube.

## Qué hay dentro

| Módulo | Lecciones | Carpeta |
|---|---|---|
| 01. Fundamentos | 4 | [`01-fundamentos`](01-fundamentos/) |
| 02. Datos | 4 | [`02-datos`](02-datos/) |
| 03. LoRA | 5 | [`03-lora`](03-lora/) |
| 04. Ajuste gestionado | 4 | [`04-gestionado`](04-gestionado/) |
| 05. Evaluación | 4 | [`05-evaluacion`](05-evaluacion/) |
| 06. Despliegue | 6 | [`06-despliegue`](06-despliegue/) |

Cada lección es una carpeta `NN-nombre` con su `README.md` y el código de la
lección. Cada `README` dice qué hay y cómo se ejecuta; la explicación del tema
está en la lección del curso.

### Módulo 01. Fundamentos

| Lección | Carpeta | Qué lleva |
|---|---|---|
| Qué es el ajuste fino y qué cambia en el modelo | `01-introduccion` | `datos.py`, `ajustar.py` y `resultados.py` |
| Prompt, recuperación o ajuste fino: cómo decidir | `02-prompt-rag-o-ajuste` | `palancas.py` y `etiquetas.py` |
| Ajuste supervisado, por refuerzo y destilación | `03-tipos-de-ajuste` | `formatos.py`, `puntuar.py` y `trampa.py` |
| Analizar tres casos y decidir | `04-caso-de-decision` | `decidir.py` y `tarifas.json` |

### Módulo 02. Datos

| Lección | Carpeta | Qué lleva |
|---|---|---|
| Formato de los ejemplos y plantillas de conversación | `01-formato-de-datos` | `formato.ipynb` |
| De dónde salen los ejemplos: registros, personas expertas y datos sintéticos | `02-obtener-datos` | `obtener.ipynb`, `generar_sinteticos.py` y `seleccionar_sinteticos.py` |
| Limpieza, equilibrio y fugas entre entrenamiento y prueba | `03-calidad-de-datos` | `auditar_calidad.py` |
| Preparar un conjunto de datos | `04-preparar-conjunto` | `preparar.py`, `comprobar.py` y `demostrar_errores.py` |

### Módulo 03. LoRA

| Lección | Carpeta | Qué lleva |
|---|---|---|
| Cómo se entrena: pérdida, épocas y tasa de aprendizaje | `01-entrenamiento` | `entrenamiento.ipynb` |
| LoRA y otras técnicas eficientes en parámetros | `02-lora` | `lora.ipynb` y `rangos.py` |
| Preparar el entorno y elegir el modelo de partida | `03-entorno` | `entorno.ipynb` |
| Tu primer ajuste con LoRA | `04-primer-ajuste` | `ajustar.py`, `probar.py` y `comparar.py` |
| Hiperparámetros que importan y cómo leer las curvas | `05-hiperparametros` | `probar_valores.py` y `curvas.ipynb` |

### Módulo 04. Ajuste gestionado

| Lección | Carpeta | Qué lleva |
|---|---|---|
| Qué ofrece el ajuste gestionado y qué no deja tocar | `01-ajuste-gestionado` | `gestionado.ipynb` |
| Lanzar y seguir un trabajo de ajuste | `02-lanzar-trabajo` | `convertir.py`, `comprobar_sdk.py`, `revisar.py`, `romper.py`, `servidor_falso.py`, `seguir.py` y `lanzar.py` |
| Coste de entrenar y de usar el modelo ajustado | `03-coste` | `coste.ipynb` y `tarifas.json` |
| Modelo abierto o servicio gestionado: comparar en un caso | `04-abierto-o-gestionado` | `propio.py`, `medir.py`, `casos.py` y `ventanas.py` |

### Módulo 05. Evaluación

| Lección | Carpeta | Qué lleva |
|---|---|---|
| Evaluar en la tarea: métricas y casos de prueba | `01-evaluar-tarea` | `evaluar_tarea.ipynb` |
| Lo que el modelo olvida: comprobar regresiones | `02-regresiones` | `regresiones.py` |
| Comparar con el modelo de partida y con un buen prompt | `03-comparar` | `comparar.py` y `comparacion.json` |
| Evaluar tu modelo ajustado | `04-informe-de-evaluacion` | `evaluar.py` y `regresiones.json` |

### Módulo 06. Despliegue

| Lección | Carpeta | Qué lleva |
|---|---|---|
| Destilar un modelo grande en uno pequeño | `01-destilacion` | `profesor.py`, `examen.py`, `entrenar.py`, `medir.py` y `caso.py` |
| Cuantización: menos memoria, misma tarea | `02-cuantizacion` | `redondear.py`, `medir.py` y `mirar.py` |
| Servir el modelo: en local y en un servicio | `03-servir` | `fusionar.py`, `tamanos.py`, `primera.py` y `lotes.py` |
| Servir tu modelo ajustado | `04-servir-modelo-ajustado` | `servidor.py`, `cliente.py`, `limites.py` y `configuracion.json` |
| Reentrenar: cuándo y con qué datos | `05-mantenimiento` | `modelo.py`, `vigilar.py`, `instruccion.py`, `reentrenar.py`, `comparar.py`, los dos CSV de bicicletas y `configuracion.json` |
| Lista de comprobación antes de producción | `06-lista-de-comprobacion` | `produccion.json`, `contrato.py`, `revisar.py` y `anotar.py` |

Las veintisiete lecciones del itinerario tienen carpeta. Fuera de ellas, el
repositorio trae [`pyproject.toml`](pyproject.toml) y [`uv.lock`](uv.lock), con
las bibliotecas y sus versiones fijadas, y [`tests/`](tests/), con las
comprobaciones que se ejecutan sin clave y sin gastar.

### Extras para practicar

Cada módulo termina con su carpeta `practicas/`: prácticas nuevas, distintas de
las de la lección, con el enunciado al principio y las comprobaciones al final
que fallan hasta que las resuelves. Su solución está en `soluciones/`.

| Módulo | Prácticas | Además |
|---|---|---|
| 01. Fundamentos | [`practicas/`](01-fundamentos/practicas/) | [`chuleta.md`](01-fundamentos/chuleta.md) y [`plantillas/evaluador.py`](01-fundamentos/plantillas/evaluador.py) |
| 02. Datos | [`practicas/`](02-datos/practicas/) | [`chuleta.md`](02-datos/chuleta.md) y [`plantillas/cliente_reintentos.py`](02-datos/plantillas/cliente_reintentos.py) |
| 03. LoRA | [`practicas/`](03-lora/practicas/) | [`chuleta.md`](03-lora/chuleta.md) y [`plantillas/plantilla_ajuste.py`](03-lora/plantillas/plantilla_ajuste.py) |
| 04. Ajuste gestionado | [`practicas/`](04-gestionado/practicas/) | [`chuleta.md`](04-gestionado/chuleta.md) y [`plantillas/lanzar_ajuste.py`](04-gestionado/plantillas/lanzar_ajuste.py) |
| 05. Evaluación | [`practicas/`](05-evaluacion/practicas/) | [`chuleta.md`](05-evaluacion/chuleta.md) y [`plantillas/significancia.py`](05-evaluacion/plantillas/significancia.py) |
| 06. Despliegue | [`practicas/`](06-despliegue/practicas/) | [`chuleta.md`](06-despliegue/chuleta.md) y [`plantillas/plantilla_servicio.py`](06-despliegue/plantillas/plantilla_servicio.py) |

## Cómo se ejecuta el código

Los cuadernos se abren en VS Code y se ejecutan de arriba abajo. Desde la
terminal, para comprobar uno entero:

```bash
uv run jupyter nbconvert --to notebook --execute --stdout 02-datos/02-obtener-datos/obtener.ipynb > /dev/null
```

Y los scripts, desde la carpeta del repositorio:

```bash
uv run python 01-fundamentos/03-tipos-de-ajuste/puntuar.py
```

Cinco detalles que conviene saber antes de ejecutar:

- **Las rutas de los datos.** En este repositorio la carpeta `datos` está dos
  niveles arriba de cada lección, así que los cuadernos la buscan con
  `Path("../../datos")` y los scripts con
  `Path(__file__).resolve().parents[2] / "datos"`. El conjunto de entrenamiento
  está en `02-datos/04-preparar-conjunto/` y el adaptador en
  `03-lora/04-primer-ajuste/salida/ajuste-v1/`; los módulos 03 a 06 apuntan a
  esas dos carpetas. En tu proyecto `datos` está al lado del cuaderno.
- **Lo que hay que ejecutar antes.** El orden que sigue el resto del
  repositorio:

```bash
uv run python datos/descargar.py
uv run python 02-datos/04-preparar-conjunto/preparar.py
uv run python 03-lora/04-primer-ajuste/ajustar.py
```

- **Los ficheros que se generan.** Algunos scripts guardan su resultado
  (`variantes_candidatas.jsonl`, `sinteticos.csv`, los JSONL del conjunto,
  `manifiesto.json`, `salida/`, `registros/`, `roto.jsonl`,
  `informe-evaluacion.md`). Esos ficheros no están en el repositorio:
  `.gitignore` los deja fuera. Las excepciones son las variantes sintéticas de
  [`datos/generados/`](datos/generados/), el `comparacion.json` de la lección 03
  del módulo 05, los dos CSV de bicicletas del módulo 06 y el `regresiones.json`
  escrito a mano de la lección 04 del módulo 05: se versionan para que las
  lecciones siguientes funcionen sin gastar.
- **Lo que descarga modelos o llama a la API.** Los módulos 01, 03, 05 y 06
  descargan `Qwen3.5-0.8B` (varios GB) y trabajan en tu CPU: es gratis, pero
  tarda. `seleccionar_sinteticos.py` y `auditar_calidad.py` descargan un modelo
  de embeddings pequeño (no gastan API). `formato.ipynb` y `coste.ipynb`
  descargan solo el tokenizador (algunos MB). Llamadas a la API y gasto de
  saldo: `generar_sinteticos.py` (30 llamadas), `coste.ipynb` y `03-comparar` en
  el modo `medir` (30 cada uno), `medir.py` del módulo 04 (10), `profesor.py` y
  `examen.py` del módulo 06 (655), `instruccion.py` (30) y `revisar.py` (10).
  Todos son mensajes cortos: el curso entero, ejecutado una vez, no llega a
  0,05 USD. El servicio de la lección 02 del módulo 04 es de mentira
  (`servidor_falso.py`), así que no gasta nada.
- **El flujo de GitHub no gasta nada.** Las pruebas y el flujo usan respuestas
  escritas a mano (un cliente falso) para la API, levantan el servicio de
  mentira y no ejecutan lo que descarga modelos: solo comprueban que compila.
  Lo que sí ejecutan está en
  [`.github/workflows/comprobar.yml`](.github/workflows/comprobar.yml).

## Los datos: Brújula

Brújula es una tienda de material de montaña que no existe. Los datos son
inventados. En el caso, hoy es viernes 2 de enero de 2026. `datos/LEEME.txt`,
que trae el zip, explica qué hay en cada fichero. Los módulos publicados usan:

| Fichero | Qué es |
|---|---|
| `mensajes.csv` | Cuarenta mensajes de clientes, con la categoría que puso una persona |
| `productos.csv` | Catálogo: categoría y precio |
| `politicas/` | Las normas de la tienda: devoluciones, envíos, garantía y calzado |

Y en `datos/generados/` hay tres ficheros que produce la lección 02 del módulo
02 con la API y que se versionan para no repetir el gasto:

| Fichero | Qué es |
|---|---|
| `variantes_candidatas.jsonl` | Las 400 candidatas generadas desde los 30 mensajes de trabajo |
| `sinteticos.csv` | Las 360 variantes seleccionadas, 72 por categoría |
| `revision_muestra.json` | La muestra de 20 candidatas para la revisión humana |

## Lo que no está aquí

Las lecciones del curso, sus vídeos y sus capturas; los retos evaluables, con
sus plantillas y sus soluciones; y el proyecto final del curso. Eso está en el
campus, en el [itinerario de AI Engineering](https://certidevs.com/itinerarios/ai-engineering/).

## Licencia

El código se publica con la licencia [MIT](LICENSE), titular CertiDevs. Úsalo,
cópialo y adáptalo.