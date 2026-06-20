# Caso de Uso: Actualizar Número de Lotería

## Identificador

CU-02

## Objetivo

Permitir modificar la información de un número de lotería registrado.

## Actores

* **Actor Principal:** Operador del Sistema
* **Actores Secundarios:** Sistema de Gestión de Lotería

## Disparador

El operador selecciona la opción "Actualizar Número de Lotería".

## Precondiciones

* El operador debe estar autenticado.
* El número de lotería debe existir en el sistema.

## Flujo Principal

1. El operador accede a la opción de actualización.
2. El sistema solicita el número de lotería a modificar.
3. El operador selecciona el registro.
4. El sistema muestra la información actual.
5. El operador modifica los datos requeridos.
6. El sistema valida la información.
7. El sistema actualiza los datos.
8. El sistema confirma la actualización exitosa.

## Flujos Alternativos

| ID    | Descripción                                                        |
| ----- | ------------------------------------------------------------------ |
| FA-01 | El operador cancela la actualización antes de guardar los cambios. |

## Flujos de Excepción

| ID    | Descripción                                                   |
| ----- | ------------------------------------------------------------- |
| FE-01 | El número de lotería no existe.                               |
| FE-02 | Los datos ingresados no cumplen las validaciones del sistema. |

## Postcondiciones

* La información del número de lotería queda actualizada.

## Reglas de Negocio

* RN-01: Solo se pueden modificar registros existentes.
* RN-02: Las modificaciones deben cumplir las reglas de validación definidas.

## Prioridad

Alta

## Frecuencia de Uso

Media

## Casos Relacionados

* CU-01
* CU-04
