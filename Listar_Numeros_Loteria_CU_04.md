# Caso de Uso: Listar Números de Lotería

## Identificador

CU-04

## Objetivo

Permitir consultar los números de lotería registrados en el sistema.

## Actores

* **Actor Principal:** Operador del Sistema
* **Actores Secundarios:** Sistema de Gestión de Lotería

## Disparador

El operador selecciona la opción "Listar Números de Lotería".

## Precondiciones

* El operador debe estar autenticado.

## Flujo Principal

1. El operador accede a la opción de consulta.
2. El sistema recupera los números de lotería registrados.
3. El sistema muestra la lista de resultados.
4. El operador consulta la información requerida.

## Flujos Alternativos

| ID    | Descripción                                                 |
| ----- | ----------------------------------------------------------- |
| FA-01 | El operador aplica filtros de búsqueda sobre los registros. |

## Flujos de Excepción

| ID    | Descripción                                  |
| ----- | -------------------------------------------- |
| FE-01 | No existen números de lotería registrados.   |
| FE-02 | Ocurre un error al recuperar la información. |

## Postcondiciones

* El operador visualiza la información solicitada.

## Reglas de Negocio

* RN-01: Solo se mostrarán registros válidos almacenados en el sistema.

## Prioridad

Alta

## Frecuencia de Uso

Alta

## Casos Relacionados

* CU-01
* CU-02
* CU-03
