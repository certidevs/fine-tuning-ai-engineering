# 01. El ajuste gestionado

`gestionado.ipynb` mira qué parámetros admite crear un trabajo de ajuste en el
SDK de Together y en el de Google, compara los nombres de lo mismo (`n_epochs`
frente a `epoch_count`, por ejemplo), comprueba qué contesta la API de ajuste de
OpenAI hoy y lee la página oficial de modelos retirados para saber cuántos
días le quedan al modelo de partida.

Las dos últimas celdas llaman a la red: una a la API, que sin el recurso
habilitado se rechaza sin gastar, y otra a una página de documentación. El
flujo de GitHub no ejecuta este cuaderno; comprueba que compila.