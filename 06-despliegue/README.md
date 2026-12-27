# Módulo 06. Despliegue

Seis lecciones para llevar el adaptado a producción: destilar lo que sabe un
modelo grande en uno pequeño, cuantizarlo para que ocupe menos, servirlo y
fundirlo, montarle un servicio, vigilarlo cuando el mundo cambia y pasarlo por
la lista de comprobación antes de publicar.

| Lección | Carpeta | Qué lleva |
|---|---|---|
| Destilación: aprender de un modelo grande | [`01-destilacion`](01-destilacion/) | `profesor.py`, `examen.py`, `entrenar.py`, `medir.py` y `caso.py` |
| Cuantización: menos bits, menos memoria | [`02-cuantizacion`](02-cuantizacion/) | `redondear.py`, `medir.py` y `mirar.py` |
| Servir el modelo: fusionar y medir el frío | [`03-servir`](03-servir/) | `fusionar.py`, `tamanos.py`, `primera.py` y `lotes.py` |
| Servir el modelo ajustado: el servicio | [`04-servir-modelo-ajustado`](04-servir-modelo-ajustado/) | `servidor.py`, `cliente.py`, `limites.py` y `configuracion.json` |
| Mantenimiento: cuando llega lo que no conoce | [`05-mantenimiento`](05-mantenimiento/) | `modelo.py`, `vigilar.py`, `instruccion.py`, `reentrenar.py`, `comparar.py`, `bicis.csv`, `bicis-prueba.csv` y `configuracion.json` |
| Lista de comprobación antes de publicar | [`06-lista-de-comprobacion`](06-lista-de-comprobacion/) | `produccion.json`, `contrato.py`, `revisar.py` y `anotar.py` |

Antes de ejecutar nada, desde la carpeta del repositorio:

```bash
uv sync
uv run python datos/descargar.py
uv run python 02-datos/04-preparar-conjunto/preparar.py
uv run python 03-lora/04-primer-ajuste/ajustar.py
```

La última orden entrena el adaptador `ajuste-v1`, que usan las lecciones 03, 04,
05 y 06 de este módulo.

El flujo de GitHub ejecuta `redondear.py` y `contrato.py`, que no descargan nada
ni llaman a nadie. Todo lo demás carga el modelo en la CPU, y cuatro programas
también llaman a la API: no se ejecutan en el flujo, solo se comprueba que
compilan. Los que gastan saldo son `profesor.py` y `examen.py` (destilación),
`instruccion.py` (mantenimiento) y `revisar.py` (la lista), todos por céntimos.

Además de las lecciones, esta carpeta tiene tres extras:

- [`chuleta.md`](chuleta.md): la sintaxis del módulo, en tabla.
- [`practicas/`](practicas/): tres prácticas nuevas para rellenar, con su
  solución en `practicas/soluciones/`. Ninguna descarga modelos ni llama a la
  API.
- [`plantillas/plantilla_servicio.py`](plantillas/plantilla_servicio.py): el
  núcleo de un servicio de modelo ajustado, sin dependencias de modelos, con sus
  pruebas.