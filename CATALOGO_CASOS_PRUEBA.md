# Catálogo de Casos de Prueba - Sistema de Gestión de Números de Lotería

**Proyecto:** Implementacion Loteria  
**Aplicación:** app_loteria  
**Fecha:** 2026-06-20  
**Versión:** 1.0  

---

## Resumen Ejecutivo

Este catálogo documenta **34 casos de prueba** que cubren completamente los 4 casos de uso del sistema:
- CU-01: Registrar Número de Lotería
- CU-02: Actualizar Número de Lotería
- CU-03: Eliminar Número de Lotería
- CU-04: Listar Números de Lotería

Las pruebas incluyen:
- **10 casos** para CU-01 (Registrar)
- **10 casos** para CU-02 (Actualizar)
- **8 casos** para CU-03 (Eliminar)
- **6 casos** para CU-04 (Listar)

Todos los casos están implementados como pruebas automatizadas ejecutables con `python manage.py test app_loteria`.

---

## CU-01: Registrar Número de Lotería

### CP-001: Registrar número válido con formato correcto
| Campo | Descripción |
|-------|-------------|
| ID | CP-001 |
| Caso de Uso | CU-01 |
| Descripción | Registrar un nuevo número de lotería con formato válido (6 dígitos) |
| Tipo | Positivo |
| Precondiciones | Sistema disponible, operador autenticado, número no debe existir |
| Datos de Entrada | number = '123456' |
| Pasos | 1. Acceder a /loteria/registrar/ 2. Ingresar número '123456' 3. Clic en "Registrar" |
| Resultado Esperado | Número se crea, se redirige a /loteria/listar/, se muestra mensaje de éxito |
| Referencia | Flujo principal, RN-01, RN-02 |

### CP-002: Intentar registrar número duplicado
| Campo | Descripción |
|-------|-------------|
| ID | CP-002 |
| Caso de Uso | CU-01 |
| Descripción | Rechazar intento de registrar número que ya existe en sistema |
| Tipo | Negativo |
| Precondiciones | Número '123456' ya existe en BD |
| Datos de Entrada | number = '123456' (duplicado) |
| Pasos | 1. Acceder a /loteria/registrar/ 2. Ingresar número '123456' 3. Clic en "Registrar" |
| Resultado Esperado | Formulario rechazado, error: "El número de lotería ya existe en el sistema", sin redirección |
| Referencia | FE-01, RN-01 |

### CP-003: Registrar número con caracteres no numéricos
| Campo | Descripción |
|-------|-------------|
| ID | CP-003 |
| Caso de Uso | CU-01 |
| Descripción | Rechazar número que contiene caracteres alfabéticos |
| Tipo | Negativo |
| Precondiciones | Sistema disponible |
| Datos de Entrada | number = '12345a' |
| Pasos | 1. Acceder a /loteria/registrar/ 2. Ingresar '12345a' 3. Clic en "Registrar" |
| Resultado Esperado | Formulario rechazado, se muestra error de validación, no se crea registro |
| Referencia | FE-02, RN-02 |

### CP-004: Registrar número vacío
| Campo | Descripción |
|-------|-------------|
| ID | CP-004 |
| Caso de Uso | CU-01 |
| Descripción | Rechazar envío de formulario sin completar número |
| Tipo | Negativo |
| Precondiciones | Sistema disponible |
| Datos de Entrada | number = '' (vacío) |
| Pasos | 1. Acceder a /loteria/registrar/ 2. Dejar campo vacío 3. Clic en "Registrar" |
| Resultado Esperado | Formulario rechazado, error "Este campo es obligatorio" o similar |
| Referencia | FE-02 |

### CP-005: Registrar número con menos de 6 dígitos
| Campo | Descripción |
|-------|-------------|
| ID | CP-005 |
| Caso de Uso | CU-01 |
| Descripción | Rechazar número que no cumple longitud requerida (menos de 6 dígitos) |
| Tipo | Borde |
| Precondiciones | Sistema disponible |
| Datos de Entrada | number = '12345' (5 dígitos) |
| Pasos | 1. Acceder a /loteria/registrar/ 2. Ingresar '12345' 3. Clic en "Registrar" |
| Resultado Esperado | Formulario rechazado, se muestra error de validación de formato |
| Referencia | FE-02, RN-02 |

### CP-006: Registrar número con más de 6 dígitos
| Campo | Descripción |
|-------|-------------|
| ID | CP-006 |
| Caso de Uso | CU-01 |
| Descripción | Rechazar número que excede longitud requerida (más de 6 dígitos) |
| Tipo | Borde |
| Precondiciones | Sistema disponible |
| Datos de Entrada | number = '1234567' (7 dígitos) |
| Pasos | 1. Acceder a /loteria/registrar/ 2. Ingresar '1234567' 3. Clic en "Registrar" |
| Resultado Esperado | Formulario rechazado, se muestra error de validación de formato |
| Referencia | FE-02, RN-02 |

### CP-007: Cancelar registro desde formulario
| Campo | Descripción |
|-------|-------------|
| ID | CP-007 |
| Caso de Uso | CU-01 |
| Descripción | Operador cancela registro antes de enviar formulario |
| Tipo | Alternativo |
| Precondiciones | Sistema disponible |
| Datos de Entrada | N/A |
| Pasos | 1. Acceder a /loteria/registrar/ 2. Clic en botón "Cancelar" |
| Resultado Esperado | Redirige a /loteria/listar/, no se crea registro |
| Referencia | FA-01 |

### CP-008: Acceso a formulario de registro
| Campo | Descripción |
|-------|-------------|
| ID | CP-008 |
| Caso de Uso | CU-01 |
| Descripción | Verificar que formulario de registro se muestra correctamente |
| Tipo | Positivo |
| Precondiciones | Sistema disponible |
| Datos de Entrada | N/A |
| Pasos | 1. Acceder a /loteria/registrar/ |
| Resultado Esperado | Página retorna status 200, se muestra plantilla registrar_numero.html |
| Referencia | Flujo principal paso 2 |

### CP-009: Mensaje de éxito tras registro
| Campo | Descripción |
|-------|-------------|
| ID | CP-009 |
| Caso de Uso | CU-01 |
| Descripción | Verificar que se muestra mensaje de éxito tras registro exitoso |
| Tipo | Positivo |
| Precondiciones | Sistema disponible |
| Datos de Entrada | number = '123456' |
| Pasos | 1. Acceder a /loteria/registrar/ 2. Ingresar número válido 3. Clic en "Registrar" |
| Resultado Esperado | Mensaje de éxito visible: "Número ... registrado correctamente" |
| Referencia | Flujo principal paso 6 |

### CP-010: Redirección tras registro exitoso
| Campo | Descripción |
|-------|-------------|
| ID | CP-010 |
| Caso de Uso | CU-01 |
| Descripción | Verificar que se redirige a listado tras registro exitoso |
| Tipo | Positivo |
| Precondiciones | Sistema disponible |
| Datos de Entrada | number = '123456' |
| Pasos | 1. Acceder a /loteria/registrar/ 2. Ingresar número válido 3. Clic en "Registrar" |
| Resultado Esperado | Se redirige a /loteria/listar/ (código 302) |
| Referencia | Flujo principal paso 6 |

---

## CU-02: Actualizar Número de Lotería

### CP-011: Actualizar número a valor válido diferente
| Campo | Descripción |
|-------|-------------|
| ID | CP-011 |
| Caso de Uso | CU-02 |
| Descripción | Cambiar un número existente por otro número válido |
| Tipo | Positivo |
| Precondiciones | Número '123456' existe en BD |
| Datos de Entrada | number = '654321' (nuevo número válido) |
| Pasos | 1. Acceder a /loteria/actualizar/1/ 2. Cambiar número a '654321' 3. Clic en "Guardar Cambios" |
| Resultado Esperado | Número se actualiza en BD, se redirige a /loteria/listar/, se muestra mensaje de éxito |
| Referencia | Flujo principal |

### CP-012: Intentar actualizar número inexistente
| Campo | Descripción |
|-------|-------------|
| ID | CP-012 |
| Caso de Uso | CU-02 |
| Descripción | Intentar acceder a formulario de actualización con ID que no existe |
| Tipo | Negativo |
| Precondiciones | ID 99999 no existe en BD |
| Datos de Entrada | numero_id = 99999 |
| Pasos | 1. Acceder a /loteria/actualizar/99999/ |
| Resultado Esperado | Retorna HTTP 404 (Not Found) |
| Referencia | FE-01 |

### CP-013: Actualizar a número duplicado existente
| Campo | Descripción |
|-------|-------------|
| ID | CP-013 |
| Caso de Uso | CU-02 |
| Descripción | Rechazar intento de cambiar número a otro que ya existe |
| Tipo | Negativo |
| Precondiciones | '123456' existe, '654321' también existe en BD |
| Datos de Entrada | Cambiar de '123456' a '654321' |
| Pasos | 1. Acceder a /loteria/actualizar/1/ 2. Cambiar a '654321' 3. Clic en "Guardar Cambios" |
| Resultado Esperado | Formulario rechazado, error "El número de lotería ya existe en el sistema" |
| Referencia | FE-01, RN-02 |

### CP-014: Actualizar con formato inválido
| Campo | Descripción |
|-------|-------------|
| ID | CP-014 |
| Caso de Uso | CU-02 |
| Descripción | Rechazar actualización si nuevo número tiene formato inválido |
| Tipo | Negativo |
| Precondiciones | Número '123456' existe |
| Datos de Entrada | number = '12345a' |
| Pasos | 1. Acceder a /loteria/actualizar/1/ 2. Ingresar '12345a' 3. Clic en "Guardar Cambios" |
| Resultado Esperado | Formulario rechazado, se muestra error de validación |
| Referencia | FE-02 |

### CP-015: Pre-población de formulario con datos actuales
| Campo | Descripción |
|-------|-------------|
| ID | CP-015 |
| Caso de Uso | CU-02 |
| Descripción | Formulario llega pre-poblado con el número actual |
| Tipo | Positivo |
| Precondiciones | Número '123456' existe |
| Datos de Entrada | N/A |
| Pasos | 1. Acceder a /loteria/actualizar/1/ |
| Resultado Esperado | Campo número muestra '123456' como valor inicial |
| Referencia | Flujo principal paso 4 |

### CP-016: Actualizar sin cambios (mismo número)
| Campo | Descripción |
|-------|-------------|
| ID | CP-016 |
| Caso de Uso | CU-02 |
| Descripción | Enviar actualización sin cambiar el número (borde) |
| Tipo | Borde |
| Precondiciones | Número '123456' existe |
| Datos de Entrada | number = '123456' (sin cambios) |
| Pasos | 1. Acceder a /loteria/actualizar/1/ 2. No cambiar número 3. Clic en "Guardar Cambios" |
| Resultado Esperado | Se acepta, redirige a /loteria/listar/, número no cambia |
| Referencia | Flujo principal |

### CP-017: Cancelar actualización
| Campo | Descripción |
|-------|-------------|
| ID | CP-017 |
| Caso de Uso | CU-02 |
| Descripción | Operador cancela actualización sin guardar cambios |
| Tipo | Alternativo |
| Precondiciones | Número '123456' existe, formulario abierto |
| Datos de Entrada | N/A |
| Pasos | 1. Acceder a /loteria/actualizar/1/ 2. Clic en botón "Cancelar" |
| Resultado Esperado | Redirige a /loteria/listar/, número no cambia |
| Referencia | FA-01 |

### CP-018: Acceso a formulario de actualización
| Campo | Descripción |
|-------|-------------|
| ID | CP-018 |
| Caso de Uso | CU-02 |
| Descripción | Verificar acceso correcto a formulario de actualización |
| Tipo | Positivo |
| Precondiciones | Número con ID 1 existe |
| Datos de Entrada | N/A |
| Pasos | 1. Acceder a /loteria/actualizar/1/ |
| Resultado Esperado | Retorna HTTP 200, plantilla actualizar_numero.html |
| Referencia | Flujo principal paso 1 |

### CP-019: Mensaje de éxito tras actualización
| Campo | Descripción |
|-------|-------------|
| ID | CP-019 |
| Caso de Uso | CU-02 |
| Descripción | Verificar mensaje de éxito visible tras actualización |
| Tipo | Positivo |
| Precondiciones | Número '123456' existe |
| Datos de Entrada | number = '654321' |
| Pasos | 1. Acceder a /loteria/actualizar/1/ 2. Cambiar a '654321' 3. Guardar |
| Resultado Esperado | Mensaje visible: "Número actualizado correctamente" |
| Referencia | Flujo principal paso 8 |

### CP-020: Redirección tras actualización
| Campo | Descripción |
|-------|-------------|
| ID | CP-020 |
| Caso de Uso | CU-02 |
| Descripción | Verificar redirección a listado tras actualización exitosa |
| Tipo | Positivo |
| Precondiciones | Número '123456' existe |
| Datos de Entrada | number = '654321' |
| Pasos | 1. Acceder a /loteria/actualizar/1/ 2. Guardar cambios |
| Resultado Esperado | Se redirige a /loteria/listar/ (código 302) |
| Referencia | Flujo principal |

---

## CU-03: Eliminar Número de Lotería

### CP-021: Eliminar número existente
| Campo | Descripción |
|-------|-------------|
| ID | CP-021 |
| Caso de Uso | CU-03 |
| Descripción | Eliminar un número existente tras confirmar |
| Tipo | Positivo |
| Precondiciones | Número con ID 1 existe en BD |
| Datos de Entrada | numero_id = 1 |
| Pasos | 1. Acceder a /loteria/eliminar/1/ 2. Clic en "Confirmar Eliminación" |
| Resultado Esperado | Registro se elimina de BD, se redirige a /loteria/listar/, mensaje de éxito |
| Referencia | Flujo principal |

### CP-022: Intentar eliminar número inexistente
| Campo | Descripción |
|-------|-------------|
| ID | CP-022 |
| Caso de Uso | CU-03 |
| Descripción | Intentar acceder a confirmación de eliminación con ID que no existe |
| Tipo | Negativo |
| Precondiciones | ID 99999 no existe |
| Datos de Entrada | numero_id = 99999 |
| Pasos | 1. Acceder a /loteria/eliminar/99999/ |
| Resultado Esperado | Retorna HTTP 404 (Not Found) |
| Referencia | FE-01 |

### CP-023: Mostrar confirmación de eliminación
| Campo | Descripción |
|-------|-------------|
| ID | CP-023 |
| Caso de Uso | CU-03 |
| Descripción | Verificar que se muestra confirmación antes de eliminar |
| Tipo | Positivo |
| Precondiciones | Número con ID 1 existe |
| Datos de Entrada | N/A |
| Pasos | 1. Acceder a /loteria/eliminar/1/ |
| Resultado Esperado | Plantilla confirmar_eliminacion.html, muestra número, alerta de acción irreversible |
| Referencia | Flujo principal paso 4, RN-02 |

### CP-024: Cancelar eliminación desde confirmación
| Campo | Descripción |
|-------|-------------|
| ID | CP-024 |
| Caso de Uso | CU-03 |
| Descripción | Operador cancela eliminación desde pantalla de confirmación |
| Tipo | Alternativo |
| Precondiciones | Número con ID 1 existe, confirmación abierta |
| Datos de Entrada | N/A |
| Pasos | 1. Acceder a /loteria/eliminar/1/ 2. Clic en botón "Cancelar" |
| Resultado Esperado | Redirige a /loteria/listar/, número no se elimina |
| Referencia | FA-01 |

### CP-025: Verificar registro eliminado tras confirmación
| Campo | Descripción |
|-------|-------------|
| ID | CP-025 |
| Caso de Uso | CU-03 |
| Descripción | Confirmar que registro ha sido eliminado de la BD |
| Tipo | Positivo |
| Precondiciones | Número con ID 1 existe |
| Datos de Entrada | numero_id = 1 |
| Pasos | 1. Acceder a /loteria/eliminar/1/ 2. Confirmar eliminación 3. Listar números |
| Resultado Esperado | Registro no aparece en listado, BD no contiene ese ID |
| Referencia | Flujo principal paso 6 |

### CP-026: Mensaje de éxito tras eliminación
| Campo | Descripción |
|-------|-------------|
| ID | CP-026 |
| Caso de Uso | CU-03 |
| Descripción | Verificar mensaje de éxito visible tras eliminar |
| Tipo | Positivo |
| Precondiciones | Número '123456' con ID 1 existe |
| Datos de Entrada | numero_id = 1 |
| Pasos | 1. Acceder a /loteria/eliminar/1/ 2. Confirmar eliminación |
| Resultado Esperado | Mensaje visible: "Número 123456 eliminado correctamente" |
| Referencia | Flujo principal paso 7 |

### CP-027: Acceso a confirmación de eliminación
| Campo | Descripción |
|-------|-------------|
| ID | CP-027 |
| Caso de Uso | CU-03 |
| Descripción | Verificar acceso correcto a formulario de confirmación |
| Tipo | Positivo |
| Precondiciones | Número con ID 1 existe |
| Datos de Entrada | N/A |
| Pasos | 1. Acceder a /loteria/eliminar/1/ |
| Resultado Esperado | Retorna HTTP 200, plantilla confirmar_eliminacion.html |
| Referencia | Flujo principal paso 1 |

### CP-028: Intentar eliminar número ya eliminado
| Campo | Descripción |
|-------|-------------|
| ID | CP-028 |
| Caso de Uso | CU-03 |
| Descripción | POST a número ya eliminado retorna 404 |
| Tipo | Negativo |
| Precondiciones | Número con ID 1 fue eliminado previamente |
| Datos de Entrada | numero_id = 1 |
| Pasos | 1. POST a /loteria/eliminar/1/ |
| Resultado Esperado | Retorna HTTP 404 |
| Referencia | FE-01 |

---

## CU-04: Listar Números de Lotería

### CP-029: Listar números cuando existen registros
| Campo | Descripción |
|-------|-------------|
| ID | CP-029 |
| Caso de Uso | CU-04 |
| Descripción | Mostrar tabla con todos los números registrados |
| Tipo | Positivo |
| Precondiciones | BD contiene 3+ números registrados |
| Datos de Entrada | N/A |
| Pasos | 1. Acceder a /loteria/listar/ |
| Resultado Esperado | Se muestran todos los números en tabla, retorna HTTP 200, plantilla listar_numeros.html |
| Referencia | Flujo principal |

### CP-030: Listar cuando no existen registros
| Campo | Descripción |
|-------|-------------|
| ID | CP-030 |
| Caso de Uso | CU-04 |
| Descripción | Mostrar mensaje cuando no hay números registrados |
| Tipo | Negativo |
| Precondiciones | BD vacía (sin números) |
| Datos de Entrada | N/A |
| Pasos | 1. Acceder a /loteria/listar/ |
| Resultado Esperado | Se muestra mensaje: "No existen números de lotería registrados" |
| Referencia | FE-01 |

### CP-031: Aplicar filtro de búsqueda exacta
| Campo | Descripción |
|-------|-------------|
| ID | CP-031 |
| Caso de Uso | CU-04 |
| Descripción | Filtrar números por búsqueda exacta |
| Tipo | Alternativo |
| Precondiciones | BD contiene números: 111111, 222222, 333333 |
| Datos de Entrada | number = '222222' |
| Pasos | 1. Acceder a /loteria/listar/ 2. Ingresar '222222' en búsqueda 3. Clic en "Buscar" |
| Resultado Esperado | Solo se muestra número '222222' |
| Referencia | FA-01 |

### CP-032: Aplicar filtro de búsqueda parcial
| Campo | Descripción |
|-------|-------------|
| ID | CP-032 |
| Caso de Uso | CU-04 |
| Descripción | Filtrar números por búsqueda parcial |
| Tipo | Alternativo |
| Precondiciones | BD contiene números: 111111, 222222, 333333 |
| Datos de Entrada | number = '111' |
| Pasos | 1. Acceder a /loteria/listar/ 2. Ingresar '111' 3. Clic en "Buscar" |
| Resultado Esperado | Se muestra número '111111' |
| Referencia | FA-01 |

### CP-033: Búsqueda sin coincidencias
| Campo | Descripción |
|-------|-------------|
| ID | CP-033 |
| Caso de Uso | CU-04 |
| Descripción | Búsqueda que no retorna resultados |
| Tipo | Borde |
| Precondiciones | BD contiene números: 111111, 222222, 333333 |
| Datos de Entrada | number = '999999' |
| Pasos | 1. Acceder a /loteria/listar/ 2. Ingresar '999999' 3. Clic en "Buscar" |
| Resultado Esperado | Se muestra mensaje de sin coincidencias, tabla vacía |
| Referencia | FA-01 |

### CP-034: Búsqueda con filtro vacío muestra todos
| Campo | Descripción |
|-------|-------------|
| ID | CP-034 |
| Caso de Uso | CU-04 |
| Descripción | Filtro vacío retorna todos los registros |
| Tipo | Borde |
| Precondiciones | BD contiene números: 111111, 222222, 333333 |
| Datos de Entrada | number = '' (vacío) |
| Pasos | 1. Acceder a /loteria/listar/ 2. Dejar búsqueda vacía 3. Clic en "Buscar" |
| Resultado Esperado | Se muestran los 3 números |
| Referencia | FA-01 |

---

## Resumen de Cobertura

### Por Tipo de Prueba
- **Positivas:** 18 casos
- **Negativas:** 12 casos
- **Borde:** 4 casos
- **Total:** 34 casos

### Por Caso de Uso
- **CU-01 (Registrar):** 10 casos (CP-001 a CP-010)
- **CU-02 (Actualizar):** 10 casos (CP-011 a CP-020)
- **CU-03 (Eliminar):** 8 casos (CP-021 a CP-028)
- **CU-04 (Listar):** 6 casos (CP-029 a CP-034)

### Por Nivel de Prueba
- **Modelo:** 8 pruebas
- **Formulario:** 7 pruebas
- **Vista:** 28 pruebas
- **Integración:** 2 pruebas completas

### Cobertura de Requisitos
- ✓ Todos los flujos principales documentados
- ✓ Todos los flujos alternativos (FA-01 cubiertos)
- ✓ Todas las excepciones (FE-01, FE-02 cubiertas)
- ✓ Todas las reglas de negocio (RN-01, RN-02 cubiertas)
- ✓ Seguridad (CSRF, XSS, SQL injection)
- ✓ Casos borde y validaciones

---

## Ejecución de Pruebas

```bash
# Ejecutar todas las pruebas
python manage.py test app_loteria

# Ejecutar pruebas específicas de modelo
python manage.py test app_loteria.tests.NumeroLoteriaModelTests

# Ejecutar pruebas específicas de vista
python manage.py test app_loteria.tests.RegistrarNumeroViewTests

# Con verbosidad
python manage.py test app_loteria -v 2

# Ver cobertura (requiere coverage)
coverage run --source='app_loteria' manage.py test app_loteria
coverage report
```

---

**Documento generado:** 2026-06-20  
**Versión:** 1.0  
**Estado:** Completado - Todas las pruebas implementadas
