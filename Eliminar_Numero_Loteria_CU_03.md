# Caso de Uso: Eliminar Número de Lotería

## Identificador

CU-03

## Objetivo

Permitir eliminar un número de lotería registrado en el sistema.

## Actores

* **Actor Principal:** Operador del Sistema
* **Actores Secundarios:** Sistema de Gestión de Lotería

## Disparador

El operador selecciona la opción "Eliminar Número de Lotería".

## Precondiciones

* El operador debe estar autenticado.
* El número de lotería debe existir.

## Flujo Principal

1. El operador accede a la opción de eliminación.
2. El sistema solicita el número de lotería a eliminar.
3. El operador selecciona el registro.
4. El sistema muestra una confirmación.
5. El operador confirma la eliminación.
6. El sistema elimina el registro.
7. El sistema informa que la operación fue exitosa.

## Flujos Alternativos

| ID    | Descripción                         |
| ----- | ----------------------------------- |
| FA-01 | El operador cancela la eliminación. |

## Flujos de Excepción

| ID    | Descripción                                   |
| ----- | --------------------------------------------- |
| FE-01 | El número de lotería no existe en el sistema. |
| FE-02 | Ocurre un error durante la eliminación.       |

## Postcondiciones

* El registro seleccionado deja de estar disponible en el sistema.

## Reglas de Negocio

* RN-01: Solo pueden eliminarse registros existentes.
* RN-02: La eliminación requiere confirmación explícita del operador.

## Prioridad

Media

## Frecuencia de Uso

Media

## Casos Relacionados

* CU-04
