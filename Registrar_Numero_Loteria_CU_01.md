# Caso de Uso: Registrar Número de Lotería

## Identificador

CU-01

## Objetivo

Permitir registrar un nuevo número de lotería en el sistema.

## Actores

* **Actor Principal:** Operador del Sistema
* **Actores Secundarios:** Sistema de Gestión de Lotería

## Disparador

El operador selecciona la opción "Registrar Número de Lotería".

## Precondiciones

* El operador debe estar autenticado en el sistema.
* El número de lotería no debe existir previamente.

## Flujo Principal

1. El operador accede a la opción de registro de número de lotería.
2. El sistema muestra el formulario de registro.
3. El operador ingresa los datos requeridos del número de lotería.
4. El sistema valida la información ingresada.
5. El sistema almacena el número de lotería.
6. El sistema confirma el registro exitoso.

## Flujos Alternativos

| ID    | Descripción                                                      |
| ----- | ---------------------------------------------------------------- |
| FA-01 | El operador cancela el registro antes de guardar la información. |

## Flujos de Excepción

| ID    | Descripción                                       |
| ----- | ------------------------------------------------- |
| FE-01 | El número de lotería ya existe en el sistema.     |
| FE-02 | Los datos ingresados son inválidos o incompletos. |

## Postcondiciones

* El número de lotería queda registrado en el sistema.
* La información queda disponible para consulta.

## Reglas de Negocio

* RN-01: El número de lotería debe ser único.
* RN-02: El número debe cumplir el formato definido por la organización.

## Prioridad

Alta

## Frecuencia de Uso

Alta

## Casos Relacionados

* CU-02
* CU-04
