# Registrar que alguien no fichó

Sirve para dejar constancia de que la persona vino a trabajar pero no registró la entrada, la salida o ninguna de
las dos, y para saber cuántas veces le pasó.

## Faltó una de las dos fichadas

No hay que hacer nada para marcarla: cuando el reloj registra solo la entrada o solo la salida, Odoo marca
**No fichó** en la asistencia. Al [cargar la hora que falta](fichadas.md), la marca queda.

## No fichó nada

1. Entrar a **Asistencias ‣ Información general ‣ Tablero** y hacer clic en **Nuevo**.
2. Elegir a la persona y cargar la hora real de entrada y de salida.
3. Tildar **No fichó** y guardar.

Si el día figuraba como ausencia, la ausencia se va sola.

## No fue la persona

Si el reloj falló, abrir la asistencia y destildar **No fichó**, para que no se le cuente.

## Ver cuántas veces pasó

1. Entrar a **Asistencias ‣ Control de fichadas ‣ Novedades y fichadas**.
2. Elegir el período. Viene propuesto el mes en curso; se puede elegir cualquier rango y acotar por sector.
3. Hacer clic en **Ver**.

![Tabla con las veces que cada persona llegó tarde, tuvo una novedad o no fichó](../../_static/img/no-ficho-consulta.png)

La tabla muestra, por persona, cuántas veces no fichó, llegó tarde o tuvo una novedad. En la vista de lista, cada
renglón abre la asistencia o la novedad.

- «No fichó» cuenta días: si faltaron la entrada y la salida del mismo día, es una vez.
- Una novedad aparece si toca el período, aunque haya empezado antes.

:::{note}
Odoo cuenta las veces. Si las repeticiones son una tardanza o una sanción lo decide RR. HH.
:::
