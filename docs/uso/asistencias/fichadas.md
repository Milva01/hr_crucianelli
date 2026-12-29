# Corregir fichadas

Cuando el reloj registró solo la entrada o solo la salida, o cuando una fichada no se pudo aplicar sola, RR. HH.
la corrige a mano.

## Cargar una fichada que falta

1. Abrir el día desde **Asistencias ‣ Control de fichadas ‣ Por regularizar** y, en la pestaña **Asistencias**, abrir la asistencia marcada en rojo.
2. Cargar la hora que falta.
3. Guardar.

El día se vuelve a evaluar solo y deja de estar por regularizar. La marca **No fichó** queda, para saber cuántas veces
pasó. Si la culpa fue del reloj, se destilda: ver [Registrar que alguien no fichó](no-ficho.md).

## Resolver las fichadas que no se aplicaron

**Asistencias ‣ Control de fichadas ‣ Fichadas por resolver** lista las fichadas que el sistema no pudo
aplicar solo. Qué hacer depende del estado:

| Estado | Qué significa | Qué hacer |
|---|---|---|
| Sin vincular | El legajo de la fichada no existe en Odoo | Cargar el legajo en la ficha de la persona y hacer clic en **Reintentar vinculación** |
| A revisar | La fichada llegó fuera de orden, anterior a asistencias ya armadas | Revisarla y corregir la asistencia a mano |

:::{seealso}
[Cargar el legajo y el CUIL](../empleados/legajo-cuil.md)
:::
