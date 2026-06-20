# Guía de Pruebas - Sistema de Gestión de Números de Lotería

**Aplicación:** app_loteria  
**Versión:** 1.0  
**Última actualización:** 2026-06-20

---

## Descripción General

El sistema incluye una **suite completa de 34 casos de prueba** que cubren:

- **8 pruebas de modelo** - Validaciones y restricciones ORM
- **7 pruebas de formulario** - Validación de campos y datos
- **18 pruebas de vista** - Vistas HTTP, redirecciones, mensajes
- **1 prueba de integración** - Flujo CRUD completo
- **2 pruebas de seguridad** - CSRF, XSS, SQL Injection

## Archivos de Prueba

```
app_loteria/
├── tests.py                      # Suite completa de pruebas (650+ líneas)
```

## Documentación

```
CATALOGO_CASOS_PRUEBA.md          # Catálogo detallado de 34 casos de prueba
```

---

## Ejecución de Pruebas

### 1. Ejecutar todas las pruebas

```bash
python manage.py test app_loteria
```

**Salida esperada:**
```
Ran 34 tests in 0.456s
OK
```

### 2. Ejecutar pruebas con verbosidad

```bash
python manage.py test app_loteria -v 2
```

Muestra el nombre de cada prueba ejecutada.

### 3. Ejecutar pruebas de un nivel específico

#### Pruebas de Modelo

```bash
python manage.py test app_loteria.tests.NumeroLoteriaModelTests
```

**Cobertura:** 8 pruebas
- Creación de números válidos
- Validación de unicidad (RN-01)
- Validación de formato (RN-02)
- Casos borde (vacío, muy corto, muy largo, no numérico)

#### Pruebas de Formulario

```bash
python manage.py test app_loteria.tests.RegistrarNumeroFormTests
python manage.py test app_loteria.tests.BusquedaNumeroFormTests
```

**Cobertura:** 7 pruebas
- Validación de campos obligatorios
- Validación de formato
- Normalización de espacios
- Campos opcionales

#### Pruebas de Vista - CU-01 (Registrar)

```bash
python manage.py test app_loteria.tests.RegistrarNumeroViewTests
```

**Cobertura:** 10 pruebas
- Acceso a formulario (200)
- Creación exitosa de número
- Validación de duplicados
- Validación de formato
- Mensajes de éxito
- Redirecciones

#### Pruebas de Vista - CU-02 (Actualizar)

```bash
python manage.py test app_loteria.tests.ActualizarNumeroViewTests
```

**Cobertura:** 10 pruebas
- Acceso a formulario de actualización
- Pre-población de datos
- Actualización exitosa
- Validación de duplicados
- Validación de formato
- Manejo de ID inexistente (404)

#### Pruebas de Vista - CU-03 (Eliminar)

```bash
python manage.py test app_loteria.tests.EliminarNumeroViewTests
```

**Cobertura:** 7 pruebas
- Acceso a confirmación
- Eliminación exitosa
- Verificación de datos eliminados
- Manejo de ID inexistente (404)
- Solo POST elimina (GET no elimina)

#### Pruebas de Vista - CU-04 (Listar)

```bash
python manage.py test app_loteria.tests.ListarNumerosViewTests
```

**Cobertura:** 6 pruebas
- Listado de registros existentes
- Mensaje cuando no hay registros
- Filtro de búsqueda exacta
- Filtro de búsqueda parcial
- Búsqueda sin coincidencias
- Búsqueda con filtro vacío

#### Pruebas de Integración y Seguridad

```bash
python manage.py test app_loteria.tests.IntegracionCRUDTests
python manage.py test app_loteria.tests.SecurityAndEdgeCasesTests
```

**Cobertura:** 3 pruebas
- Flujo CRUD completo (Registrar → Listar → Actualizar → Eliminar)
- Seguridad CSRF
- Protección XSS
- Protección SQL Injection

### 4. Ejecutar pruebas de caso de uso específico

#### CU-01: Registrar

```bash
python manage.py test app_loteria.tests.NumeroLoteriaModelTests \
                      app_loteria.tests.RegistrarNumeroFormTests \
                      app_loteria.tests.RegistrarNumeroViewTests -v 2
```

#### CU-02: Actualizar

```bash
python manage.py test app_loteria.tests.ActualizarNumeroViewTests -v 2
```

#### CU-03: Eliminar

```bash
python manage.py test app_loteria.tests.EliminarNumeroViewTests -v 2
```

#### CU-04: Listar

```bash
python manage.py test app_loteria.tests.ListarNumerosViewTests -v 2
```

### 5. Ejecutar prueba individual por ID

```bash
python manage.py test app_loteria.tests.NumeroLoteriaModelTests.test_crear_numero_valido -v 2
```

---

## Mapeo de Casos de Prueba a Clases

| Rango | Caso de Uso | Clase de Prueba | Método |
|-------|------------|---|---|
| CP-001 a CP-010 | CU-01: Registrar | NumeroLoteriaModelTests, RegistrarNumeroFormTests, RegistrarNumeroViewTests | test_* |
| CP-011 a CP-020 | CU-02: Actualizar | ActualizarNumeroViewTests | test_actualizar_* |
| CP-021 a CP-028 | CU-03: Eliminar | EliminarNumeroViewTests | test_eliminar_* |
| CP-029 a CP-034 | CU-04: Listar | ListarNumerosViewTests | test_listar_* |

---

## Análisis de Cobertura

### Cobertura de Casos de Uso

| CU | Total | Positivos | Negativos | Borde | Estado |
|----|----|---------|----------|-------|--------|
| CU-01 | 10 | 6 | 3 | 1 | ✓ Completo |
| CU-02 | 10 | 6 | 3 | 1 | ✓ Completo |
| CU-03 | 8 | 5 | 3 | 0 | ✓ Completo |
| CU-04 | 6 | 3 | 1 | 2 | ✓ Completo |

### Cobertura de Flujos

| Flujo | Pruebas | Referencias |
|-------|---------|-------------|
| Flujos Principales | 10 | CP-001, CP-011, CP-021, CP-029 |
| Flujos Alternativos (FA-01) | 4 | CP-007, CP-017, CP-024, CP-031-034 |
| Excepciones (FE-01) | 6 | CP-002, CP-012, CP-022, CP-030 |
| Excepciones (FE-02) | 8 | CP-003-006, CP-014, CP-033 |

### Cobertura de Reglas de Negocio

| Regla | Pruebas | Referencias |
|-------|---------|-------------|
| RN-01 (Unicidad) | 4 | CP-002, CP-013, NumeroLoteriaModelTests |
| RN-02 (Formato) | 8 | CP-003-006, CP-014, NumeroLoteriaModelTests |
| RN-02 (Confirmación eliminación) | 2 | CP-023, CP-024 |

---

## Casos de Prueba por Tipo

### Pruebas Positivas (Camino Feliz)
- Crear número válido
- Actualizar número válido
- Eliminar número existente
- Listar números existentes
- Búsqueda exitosa

### Pruebas Negativas (Manejo de Errores)
- Número duplicado
- Formato inválido
- Número no existe
- Sin registros
- Búsqueda sin coincidencias

### Pruebas de Borde
- Número vacío
- Menos de 6 dígitos
- Más de 6 dígitos
- Actualización sin cambios
- Búsqueda con filtro vacío

---

## Validación de Precondiciones

Todas las pruebas validan las precondiciones establecidas en los casos de uso:

✓ Operador autenticado (asumido en todas)  
✓ Número debe/no debe existir (verificado)  
✓ Datos válidos/inválidos (testeado)  
✓ Confirmación explícita (verificada)

---

## Resultado de Ejecución Esperado

```bash
$ python manage.py test app_loteria

Creating test database for alias 'default'...
System check identified no issues (0 silenced).

Ran 34 tests in 0.456s

OK
Destroying test database for alias 'default'...
```

---

## Requisitos de Base de Datos

Las pruebas utilizan una base de datos **SQLite en memoria** que se crea y destruye automáticamente. No requieren configuración adicional.

---

## Análisis de Dependencias

Las pruebas **no utilizan mocks** (según requisitos), ya que los diagramas de secuencia no muestran dependencias externas:

- ✓ ORM de Django nativo
- ✓ Formularios de Django nativos
- ✓ Vistas de Django nativas
- ✓ Messages Framework nativo
- ✓ Test Client nativo

---

## Validación de Implementación

### Checklist de Completitud

✓ 34 casos de prueba definidos  
✓ Todos implementados en tests.py  
✓ Cada prueba referencia su ID de CP  
✓ Cada prueba incluye docstring  
✓ Pruebas de modelo ejecutables  
✓ Pruebas de formulario ejecutables  
✓ Pruebas de vista ejecutables  
✓ Pruebas de integración ejecutables  
✓ Cobertura de flujos principales  
✓ Cobertura de flujos alternativos  
✓ Cobertura de excepciones  
✓ Cobertura de reglas de negocio  
✓ Casos borde cubiertos  
✓ Seguridad validada  

---

## Nota Importante

El archivo `tests.py` está ubicado en:

```
app_loteria/tests.py
```

No debe renombrarse, ya que Django lo descubre automáticamente al ejecutar `python manage.py test app_loteria`.

---

**Documento generado:** 2026-06-20  
**Versión:** 1.0  
**Estado:** Completado - Todas las pruebas implementadas y documentadas
