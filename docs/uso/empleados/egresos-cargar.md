# Registrar una baja

Cada baja queda registrada como un egreso, con el legajo, el sector y el puesto que la persona tenía. La carga
RR. HH. Los egresos están en **Empleados ‣ Egresos**.

## Cargar la baja desde la lista

1. En **Empleados**, con la vista de lista, buscar a la persona y hacer clic en **Registrar baja**, al final de
   la fila.
2. Cargar la **Fecha de egreso** y el **Motivo**.
3. Guardar.

![Lista de empleados con Registrar baja en cada fila](../../_static/img/empleados-baja.png)

El botón no aparece si la persona ya tiene una baja programada.

## Cargar la baja desde la ficha

1. Abrir la ficha de la persona y elegir **Archivar** en el engranaje, al lado del nombre.
2. Cargar la **Fecha de finalización del contrato** y el **Motivo de salida**.
3. Confirmar.

| Fecha | Qué pasa |
|---|---|
| Hoy o anterior | La ficha se archiva en el momento y el legajo queda libre |
| Futura | La baja queda **programada** y se hace efectiva sola ese día |

:::{note}
Una persona puede tener una sola baja programada a la vez.
:::

## Cargar la baja desde Egresos

1. Entrar a **Empleados ‣ Egresos** y hacer clic en **Nuevo**.
2. Elegir el **Empleado**, la **Fecha de egreso** y el **Motivo**.
3. Guardar.

Desde la lista o desde Egresos vale la misma regla: con fecha futura queda programada; con fecha de hoy o anterior se hace efectiva al guardar.

## Estados de un egreso

| Estado | Qué significa |
|---|---|
| **Programada** | La baja tiene fecha futura. La persona sigue activa y su ficha muestra un aviso |
| **Efectiva** | La baja ya se aplicó y la ficha quedó archivada |
| **Anulada** | La baja se dejó sin efecto |

En la lista de empleados, el filtro **Con baja programada** muestra a quienes tienen una baja pendiente. Desde
el aviso de la ficha, **Ver el egreso** abre la baja.

:::{seealso}
- [Reprogramar o anular una baja](egresos-modificar.md)
- [Configurar los motivos de salida](../../administracion/motivos-salida.md)
:::
