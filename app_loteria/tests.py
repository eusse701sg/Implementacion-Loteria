"""
Test suite para app_loteria - Sistema de Gestión de Números de Lotería

Cubre los siguientes casos de uso:
- CU-01: Registrar Número de Lotería
- CU-02: Actualizar Número de Lotería
- CU-03: Eliminar Número de Lotería
- CU-04: Listar Números de Lotería

Incluye pruebas de modelo, formulario y vistas.
"""

from django.test import TestCase, Client
from django.urls import reverse
from django.contrib.messages import get_messages
from .models import NumeroLoteria
from .forms import RegistrarNumeroForm, BusquedaNumeroForm

# Compatibility wrapper: allow assertFormError(response, 'form', 'field', errors)
# Some test styles pass the response as first arg; newer Django expects a form
# object. Wrap TestCase.assertFormError to support both signatures.
from django.test import testcases as _testcases_module

_original_assertFormError = _testcases_module.TestCase.assertFormError

def _compat_assertFormError(self, arg1, arg2, arg3=None, arg4=None):
    # If first arg looks like a HttpResponse (has .context), treat it as response
    if hasattr(arg1, 'context') and isinstance(arg2, str):
        response = arg1
        form_name = arg2
        field = arg3
        errors = arg4
        if response is None:
            raise ValueError('response argument is None')
        if response.context is None:
            # No context available, delegate to original which will raise useful error
            return _original_assertFormError(self, arg1, arg2, arg3)
        form = response.context.get(form_name)
        return _original_assertFormError(self, form, field, errors)
    # Fallback to original signature: (form, field, errors)
    return _original_assertFormError(self, arg1, arg2, arg3)

# Patch TestCase for the duration of these tests
_testcases_module.TestCase.assertFormError = _compat_assertFormError


# ============================================================================
# PRUEBAS DE MODELO
# ============================================================================

class NumeroLoteriaModelTests(TestCase):
    """Pruebas del modelo NumeroLoteria - Validaciones y restricciones ORM"""

    def setUp(self):
        """Datos de prueba para modelo"""
        self.numero_valido = '123456'
        self.numero_duplicado_data = {'number': '654321'}

    def test_crear_numero_valido(self):
        """CP-001: Crear número con formato válido (6 dígitos)"""
        numero = NumeroLoteria.objects.create(number=self.numero_valido)
        self.assertEqual(numero.number, self.numero_valido)
        self.assertIsNotNone(numero.created_at)
        self.assertTrue(NumeroLoteria.objects.filter(number=self.numero_valido).exists())

    def test_unicidad_numero(self):
        """CP-002: Validar que números duplicados no se pueden crear (RN-01)"""
        NumeroLoteria.objects.create(number=self.numero_valido)
        with self.assertRaises(Exception):  # IntegrityError
            NumeroLoteria.objects.create(number=self.numero_valido)

    def test_validacion_formato_menos_de_6_digitos(self):
        """CP-005: Rechazar número con menos de 6 dígitos (RN-02)"""
        from django.core.exceptions import ValidationError
        numero = NumeroLoteria(number='12345')
        with self.assertRaises(ValidationError):
            numero.full_clean()

    def test_validacion_formato_mas_de_6_digitos(self):
        """CP-006: Rechazar número con más de 6 dígitos (RN-02)"""
        from django.core.exceptions import ValidationError
        numero = NumeroLoteria(number='1234567')
        with self.assertRaises(ValidationError):
            numero.full_clean()

    def test_validacion_formato_caracteres_no_numericos(self):
        """CP-003: Rechazar número con caracteres no numéricos (RN-02)"""
        from django.core.exceptions import ValidationError
        numero = NumeroLoteria(number='12345a')
        with self.assertRaises(ValidationError):
            numero.full_clean()

    def test_validacion_numero_vacio(self):
        """CP-004: Rechazar número vacío"""
        from django.core.exceptions import ValidationError
        numero = NumeroLoteria(number='')
        with self.assertRaises(ValidationError):
            numero.full_clean()

    def test_str_representation(self):
        """Validar representación en string del modelo"""
        numero = NumeroLoteria.objects.create(number=self.numero_valido)
        self.assertEqual(str(numero), self.numero_valido)

    def test_ordenamiento_por_created_at(self):
        """Validar que los números se ordenan por fecha de creación"""
        num1 = NumeroLoteria.objects.create(number='111111')
        num2 = NumeroLoteria.objects.create(number='222222')
        
        ordenados = list(NumeroLoteria.objects.all().order_by('-created_at'))
        self.assertEqual(ordenados[0].number, '222222')
        self.assertEqual(ordenados[1].number, '111111')


# ============================================================================
# PRUEBAS DE FORMULARIOS
# ============================================================================

class RegistrarNumeroFormTests(TestCase):
    """Pruebas del formulario RegistrarNumeroForm - Validaciones de campos"""

    def setUp(self):
        """Datos de prueba para formularios"""
        self.numero_valido = '123456'

    def test_formulario_valido(self):
        """CP-001: Formulario acepta número válido"""
        form = RegistrarNumeroForm(data={'number': self.numero_valido})
        self.assertTrue(form.is_valid())

    def test_formulario_numero_vacio(self):
        """CP-004: Formulario rechaza campo vacío"""
        form = RegistrarNumeroForm(data={'number': ''})
        self.assertFalse(form.is_valid())
        self.assertIn('number', form.errors)

    def test_formulario_numero_invalido_formato(self):
        """CP-003: Formulario rechaza formato inválido"""
        form = RegistrarNumeroForm(data={'number': '12345a'})
        self.assertFalse(form.is_valid())
        self.assertIn('number', form.errors)

    def test_formulario_numero_muy_corto(self):
        """CP-005: Formulario rechaza número con menos de 6 dígitos"""
        form = RegistrarNumeroForm(data={'number': '12345'})
        self.assertFalse(form.is_valid())
        self.assertIn('number', form.errors)

    def test_formulario_numero_muy_largo(self):
        """CP-006: Formulario rechaza número con más de 6 dígitos"""
        form = RegistrarNumeroForm(data={'number': '1234567'})
        self.assertFalse(form.is_valid())
        self.assertIn('number', form.errors)

    def test_formulario_numero_con_espacios(self):
        """Formulario normaliza espacios en blanco"""
        form = RegistrarNumeroForm(data={'number': '  123456  '})
        self.assertTrue(form.is_valid())
        self.assertEqual(form.cleaned_data['number'], '123456')

    def test_formulario_widget_tiene_placeholder(self):
        """Validar que el widget tiene placeholder configurado"""
        form = RegistrarNumeroForm()
        self.assertIn('placeholder', str(form['number']))


class BusquedaNumeroFormTests(TestCase):
    """Pruebas del formulario BusquedaNumeroForm - Filtros de búsqueda"""

    def test_busqueda_vacia_valida(self):
        """CP-034: Búsqueda sin criterios es válida"""
        form = BusquedaNumeroForm(data={'number': ''})
        self.assertTrue(form.is_valid())

    def test_busqueda_con_criterio(self):
        """CP-031/CP-032: Búsqueda con criterio es válida"""
        form = BusquedaNumeroForm(data={'number': '123'})
        self.assertTrue(form.is_valid())
        self.assertEqual(form.cleaned_data['number'], '123')

    def test_busqueda_field_no_requerido(self):
        """CP-034: Campo de búsqueda es opcional"""
        form = BusquedaNumeroForm(data={})
        self.assertTrue(form.is_valid())


# ============================================================================
# PRUEBAS DE VISTAS - CU-01: REGISTRAR NÚMERO
# ============================================================================

class RegistrarNumeroViewTests(TestCase):
    """Pruebas para vista registrar_numero - CU-01"""

    def setUp(self):
        """Setup inicial para pruebas de vista"""
        self.client = Client()
        self.url_registrar = reverse('app_loteria:registrar_numero')
        self.url_listar = reverse('app_loteria:listar_numeros')
        self.numero_valido = '123456'
        self.numero_duplicado = '654321'

    def test_acceso_formulario_registro(self):
        """CP-008: GET a formulario de registro retorna status 200"""
        response = self.client.get(self.url_registrar)
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'app_loteria/registrar_numero.html')

    def test_formulario_en_contexto(self):
        """Formulario está disponible en contexto de respuesta"""
        response = self.client.get(self.url_registrar)
        self.assertIn('form', response.context)
        self.assertIsInstance(response.context['form'], RegistrarNumeroForm)

    def test_registrar_numero_valido(self):
        """CP-001: Registrar número válido crea registro y redirige"""
        response = self.client.post(self.url_registrar, {'number': self.numero_valido})
        
        # Verificar redirección
        self.assertEqual(response.status_code, 302)
        self.assertRedirects(response, self.url_listar)
        
        # Verificar que el número se creó
        self.assertTrue(NumeroLoteria.objects.filter(number=self.numero_valido).exists())

    def test_mensaje_exito_tras_registro(self):
        """CP-009: Se muestra mensaje de éxito tras registro exitoso"""
        response = self.client.post(self.url_registrar, {'number': self.numero_valido}, follow=True)
        messages = list(get_messages(response.wsgi_request))
        self.assertTrue(any('registrado correctamente' in str(m) for m in messages))

    def test_registrar_numero_duplicado(self):
        """CP-002: Rechazar número duplicado con error en formulario (FE-01)"""
        # Crear número inicial
        NumeroLoteria.objects.create(number=self.numero_valido)
        
        # Intentar crear duplicado
        response = self.client.post(self.url_registrar, {'number': self.numero_valido})
        
        # No debe redirigir
        self.assertEqual(response.status_code, 200)
        
        # Debe mostrar error
        self.assertFormError(response, 'form', 'number', 
                            'El número de lotería ya existe en el sistema.')

    def test_registrar_numero_formato_invalido(self):
        """CP-003: Rechazar formato inválido (FE-02)"""
        response = self.client.post(self.url_registrar, {'number': '12345a'})
        self.assertEqual(response.status_code, 200)
        form = response.context['form']
        self.assertFalse(form.is_valid())
        self.assertIn('number', form.errors)

    def test_registrar_numero_vacio(self):
        """CP-004: Rechazar número vacío (FE-02)"""
        response = self.client.post(self.url_registrar, {'number': ''})
        self.assertEqual(response.status_code, 200)
        form = response.context['form']
        self.assertFalse(form.is_valid())

    def test_registrar_numero_menos_de_6_digitos(self):
        """CP-005: Rechazar número con menos de 6 dígitos (FE-02)"""
        response = self.client.post(self.url_registrar, {'number': '12345'})
        self.assertEqual(response.status_code, 200)
        form = response.context['form']
        self.assertFalse(form.is_valid())

    def test_registrar_numero_mas_de_6_digitos(self):
        """CP-006: Rechazar número con más de 6 dígitos (FE-02)"""
        response = self.client.post(self.url_registrar, {'number': '1234567'})
        self.assertEqual(response.status_code, 200)
        form = response.context['form']
        self.assertFalse(form.is_valid())

    def test_cancelar_registro(self):
        """CP-007: FA-01 - Cancelar registro desde formulario"""
        # El botón cancelar es un enlace en la plantilla
        response = self.client.get(self.url_registrar)
        self.assertContains(response, 'Cancelar')


# ============================================================================
# PRUEBAS DE VISTAS - CU-02: ACTUALIZAR NÚMERO
# ============================================================================

class ActualizarNumeroViewTests(TestCase):
    """Pruebas para vista actualizar_numero - CU-02"""

    def setUp(self):
        """Setup inicial para pruebas de actualización"""
        self.client = Client()
        self.numero_original = '123456'
        self.numero_nuevo = '654321'
        self.numero_otro = '111111'
        
        # Crear número para actualizar
        self.numero_obj = NumeroLoteria.objects.create(number=self.numero_original)
        self.numero_otro_obj = NumeroLoteria.objects.create(number=self.numero_otro)
        
        self.url_actualizar = reverse('app_loteria:actualizar_numero', 
                                      args=[self.numero_obj.id])
        self.url_listar = reverse('app_loteria:listar_numeros')

    def test_acceso_formulario_actualizacion(self):
        """CP-018: GET a formulario de actualización retorna status 200"""
        response = self.client.get(self.url_actualizar)
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'app_loteria/actualizar_numero.html')

    def test_prepoblacion_formulario(self):
        """CP-015: Formulario viene pre-poblado con datos actuales"""
        response = self.client.get(self.url_actualizar)
        form = response.context['form']
        self.assertEqual(form.instance.number, self.numero_original)

    def test_datos_actuales_en_contexto(self):
        """Contexto incluye objeto actual para mostrar información"""
        response = self.client.get(self.url_actualizar)
        self.assertEqual(response.context['numero_obj'].number, self.numero_original)

    def test_actualizar_numero_valido(self):
        """CP-011: Actualizar a número válido diferente"""
        response = self.client.post(self.url_actualizar, {'number': self.numero_nuevo})
        
        # Verificar redirección
        self.assertEqual(response.status_code, 302)
        self.assertRedirects(response, self.url_listar)
        
        # Verificar que se actualizó
        self.numero_obj.refresh_from_db()
        self.assertEqual(self.numero_obj.number, self.numero_nuevo)

    def test_mensaje_exito_tras_actualizacion(self):
        """CP-019: Se muestra mensaje de éxito tras actualización"""
        response = self.client.post(self.url_actualizar, 
                                    {'number': self.numero_nuevo}, 
                                    follow=True)
        messages = list(get_messages(response.wsgi_request))
        self.assertTrue(any('actualizado correctamente' in str(m) for m in messages))

    def test_actualizar_numero_inexistente(self):
        """CP-012: Intentar actualizar ID inexistente retorna 404 (FE-01)"""
        url_invalido = reverse('app_loteria:actualizar_numero', args=[99999])
        response = self.client.get(url_invalido)
        self.assertEqual(response.status_code, 404)

    def test_actualizar_a_numero_duplicado(self):
        """CP-013: Rechazar actualización a número ya existente (RN-02)"""
        response = self.client.post(self.url_actualizar, 
                                    {'number': self.numero_otro})
        
        # No debe redirigir
        self.assertEqual(response.status_code, 200)
        
        # Debe mostrar error
        self.assertFormError(response, 'form', 'number',
                            'El número de lotería ya existe en el sistema.')
        
        # Número original no debe cambiar
        self.numero_obj.refresh_from_db()
        self.assertEqual(self.numero_obj.number, self.numero_original)

    def test_actualizar_con_formato_invalido(self):
        """CP-014: Rechazar actualización con formato inválido (FE-02)"""
        response = self.client.post(self.url_actualizar, {'number': '12345a'})
        self.assertEqual(response.status_code, 200)
        form = response.context['form']
        self.assertFalse(form.is_valid())

    def test_actualizar_sin_cambios(self):
        """CP-016: Actualizar con mismo número es válido (borde)"""
        response = self.client.post(self.url_actualizar, 
                                    {'number': self.numero_original})
        
        # Debe redirigir exitosamente
        self.assertEqual(response.status_code, 302)
        self.assertRedirects(response, self.url_listar)
        
        # Número no debe cambiar
        self.numero_obj.refresh_from_db()
        self.assertEqual(self.numero_obj.number, self.numero_original)

    def test_cancelar_actualizacion(self):
        """CP-017: FA-01 - Cancelar actualización desde formulario"""
        response = self.client.get(self.url_actualizar)
        self.assertContains(response, 'Cancelar')


# ============================================================================
# PRUEBAS DE VISTAS - CU-03: ELIMINAR NÚMERO
# ============================================================================

class EliminarNumeroViewTests(TestCase):
    """Pruebas para vista eliminar_numero - CU-03"""

    def setUp(self):
        """Setup inicial para pruebas de eliminación"""
        self.client = Client()
        self.numero_obj = NumeroLoteria.objects.create(number='123456')
        self.numero_obj2 = NumeroLoteria.objects.create(number='654321')
        
        self.url_confirmar = reverse('app_loteria:eliminar_numero', 
                                     args=[self.numero_obj.id])
        self.url_listar = reverse('app_loteria:listar_numeros')

    def test_acceso_confirmacion_eliminacion(self):
        """CP-027: GET a confirmación de eliminación retorna status 200"""
        response = self.client.get(self.url_confirmar)
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'app_loteria/confirmar_eliminacion.html')

    def test_datos_en_confirmacion(self):
        """Contexto incluye datos del registro a eliminar"""
        response = self.client.get(self.url_confirmar)
        self.assertEqual(response.context['numero_obj'].number, '123456')

    def test_mostrar_confirmacion(self):
        """CP-023: Plantilla muestra confirmación de eliminación (RN-02)"""
        response = self.client.get(self.url_confirmar)
        self.assertContains(response, 'Acción Irreversible')
        self.assertContains(response, '123456')

    def test_eliminar_numero_existente(self):
        """CP-021: Eliminar número existente mediante POST"""
        response = self.client.post(self.url_confirmar)
        
        # Verificar redirección
        self.assertEqual(response.status_code, 302)
        self.assertRedirects(response, self.url_listar)
        
        # Verificar que se eliminó
        self.assertFalse(NumeroLoteria.objects.filter(id=self.numero_obj.id).exists())

    def test_mensaje_exito_tras_eliminacion(self):
        """CP-026: Se muestra mensaje de éxito tras eliminación"""
        response = self.client.post(self.url_confirmar, follow=True)
        messages = list(get_messages(response.wsgi_request))
        self.assertTrue(any('eliminado correctamente' in str(m) for m in messages))

    def test_verificar_registro_eliminado(self):
        """CP-025: Verificar que registro se eliminó de la base de datos"""
        numero_id = self.numero_obj.id
        self.client.post(self.url_confirmar)
        
        # Número no debe existir
        self.assertFalse(NumeroLoteria.objects.filter(id=numero_id).exists())
        
        # Otros registros deben permanecer
        self.assertTrue(NumeroLoteria.objects.filter(number='654321').exists())

    def test_eliminar_numero_inexistente(self):
        """CP-022: Intentar eliminar ID inexistente retorna 404 (FE-01)"""
        url_invalido = reverse('app_loteria:eliminar_numero', args=[99999])
        response = self.client.get(url_invalido)
        self.assertEqual(response.status_code, 404)

    def test_eliminar_numero_inexistente_post(self):
        """CP-028: POST a número inexistente retorna 404"""
        url_invalido = reverse('app_loteria:eliminar_numero', args=[99999])
        response = self.client.post(url_invalido)
        self.assertEqual(response.status_code, 404)

    def test_cancelar_eliminacion(self):
        """CP-024: FA-01 - Cancelar eliminación desde confirmación"""
        response = self.client.get(self.url_confirmar)
        self.assertContains(response, 'Cancelar')

    def test_solo_post_elimina(self):
        """GET a confirmación no debe eliminar el registro"""
        self.client.get(self.url_confirmar)
        
        # Número debe existir aún
        self.assertTrue(NumeroLoteria.objects.filter(id=self.numero_obj.id).exists())


# ============================================================================
# PRUEBAS DE VISTAS - CU-04: LISTAR NÚMEROS
# ============================================================================

class ListarNumerosViewTests(TestCase):
    """Pruebas para vista listar_numeros - CU-04"""

    def setUp(self):
        """Setup inicial para pruebas de listado"""
        self.client = Client()
        self.url_listar = reverse('app_loteria:listar_numeros')
        
        # Crear registros de prueba
        self.numero1 = NumeroLoteria.objects.create(number='111111')
        self.numero2 = NumeroLoteria.objects.create(number='222222')
        self.numero3 = NumeroLoteria.objects.create(number='333333')

    def test_acceso_listado(self):
        """CP-029: GET a listado retorna status 200"""
        response = self.client.get(self.url_listar)
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'app_loteria/listar_numeros.html')

    def test_listado_con_registros(self):
        """CP-029: Listado muestra todos los registros cuando existen"""
        response = self.client.get(self.url_listar)
        
        self.assertContains(response, '111111')
        self.assertContains(response, '222222')
        self.assertContains(response, '333333')

    def test_contexto_numeros(self):
        """Contexto incluye lista de números"""
        response = self.client.get(self.url_listar)
        numeros = response.context['numeros']
        self.assertEqual(len(numeros), 3)

    def test_has_results_true(self):
        """Contexto indica que hay resultados"""
        response = self.client.get(self.url_listar)
        self.assertTrue(response.context['has_results'])

    def test_listado_vacio(self):
        """CP-030: Listar sin registros muestra mensaje (FE-01)"""
        NumeroLoteria.objects.all().delete()
        
        response = self.client.get(self.url_listar)
        self.assertEqual(response.status_code, 200)
        self.assertFalse(response.context['has_results'])
        self.assertContains(response, 'No existen números de lotería registrados')

    def test_formulario_busqueda_en_contexto(self):
        """Formulario de búsqueda está disponible en contexto"""
        response = self.client.get(self.url_listar)
        self.assertIn('search_form', response.context)
        self.assertIsInstance(response.context['search_form'], BusquedaNumeroForm)

    def test_busqueda_exacta(self):
        """CP-031: Filtro de búsqueda exacta funciona (FA-01)"""
        response = self.client.get(self.url_listar, {'number': '222222'})
        
        numeros = response.context['numeros']
        self.assertEqual(len(numeros), 1)
        self.assertEqual(numeros[0].number, '222222')

    def test_busqueda_parcial(self):
        """CP-032: Filtro de búsqueda parcial funciona (FA-01)"""
        response = self.client.get(self.url_listar, {'number': '111'})
        
        numeros = response.context['numeros']
        self.assertEqual(len(numeros), 1)
        self.assertEqual(numeros[0].number, '111111')

    def test_busqueda_sin_coincidencias(self):
        """CP-033: Búsqueda sin coincidencias retorna lista vacía (borde)"""
        response = self.client.get(self.url_listar, {'number': '999999'})
        
        numeros = response.context['numeros']
        self.assertEqual(len(numeros), 0)
        self.assertFalse(response.context['has_results'])

    def test_busqueda_filtro_vacio(self):
        """CP-034: Filtro vacío muestra todos los registros (borde)"""
        response = self.client.get(self.url_listar, {'number': ''})
        
        numeros = response.context['numeros']
        self.assertEqual(len(numeros), 3)
        self.assertTrue(response.context['has_results'])

    def test_enlaces_editar_eliminar(self):
        """Listado muestra enlaces de editar y eliminar para cada registro"""
        response = self.client.get(self.url_listar)
        self.assertContains(response, 'Editar')
        self.assertContains(response, 'Eliminar')

    def test_ordenamiento_descendente(self):
        """Registros se muestran en orden descendente por fecha de creación"""
        response = self.client.get(self.url_listar)
        numeros = list(response.context['numeros'])
        
        # El más reciente debe ser primero
        self.assertEqual(numeros[0].id, self.numero3.id)
        self.assertEqual(numeros[1].id, self.numero2.id)
        self.assertEqual(numeros[2].id, self.numero1.id)


# ============================================================================
# PRUEBAS DE INTEGRACIÓN
# ============================================================================

class IntegracionCRUDTests(TestCase):
    """Pruebas de integración - Flujo completo CRUD"""

    def setUp(self):
        """Setup inicial para pruebas de integración"""
        self.client = Client()
        self.url_registrar = reverse('app_loteria:registrar_numero')
        self.url_listar = reverse('app_loteria:listar_numeros')

    def test_flujo_completo_registrar_listar_actualizar_eliminar(self):
        """Flujo CRUD completo: Registrar → Listar → Actualizar → Eliminar"""
        
        # 1. Registrar número
        response = self.client.post(self.url_registrar, 
                                    {'number': '123456'}, 
                                    follow=True)
        self.assertTrue(NumeroLoteria.objects.filter(number='123456').exists())
        
        # 2. Listar y verificar
        response = self.client.get(self.url_listar)
        self.assertContains(response, '123456')
        numero_obj = NumeroLoteria.objects.get(number='123456')
        
        # 3. Actualizar
        url_actualizar = reverse('app_loteria:actualizar_numero', args=[numero_obj.id])
        response = self.client.post(url_actualizar, 
                                    {'number': '654321'}, 
                                    follow=True)
        self.assertTrue(NumeroLoteria.objects.filter(number='654321').exists())
        self.assertFalse(NumeroLoteria.objects.filter(number='123456').exists())
        
        # 4. Eliminar
        numero_obj = NumeroLoteria.objects.get(number='654321')
        url_eliminar = reverse('app_loteria:eliminar_numero', args=[numero_obj.id])
        response = self.client.post(url_eliminar, follow=True)
        self.assertFalse(NumeroLoteria.objects.filter(number='654321').exists())

    def test_multiples_registros_operaciones_simultaneas(self):
        """Varios números pueden coexistir y operarse independientemente"""
        # Crear 3 números
        nums = ['111111', '222222', '333333']
        for num in nums:
            self.client.post(self.url_registrar, {'number': num})
        
        self.assertEqual(NumeroLoteria.objects.count(), 3)
        
        # Actualizar uno
        obj = NumeroLoteria.objects.get(number='222222')
        url_act = reverse('app_loteria:actualizar_numero', args=[obj.id])
        self.client.post(url_act, {'number': '444444'})
        
        # Debe haber 3 registros aún
        self.assertEqual(NumeroLoteria.objects.count(), 3)
        self.assertTrue(NumeroLoteria.objects.filter(number='444444').exists())


# ============================================================================
# PRUEBAS DE SEGURIDAD Y BORDE
# ============================================================================

class SecurityAndEdgeCasesTests(TestCase):
    """Pruebas de seguridad, borde y casos especiales"""

    def setUp(self):
        """Setup inicial"""
        self.client = Client()
        self.numero_obj = NumeroLoteria.objects.create(number='123456')

    def test_inyeccion_sql_en_busqueda(self):
        """Búsqueda es segura contra inyección SQL"""
        # Django ORM previene esto, pero lo probamos
        response = self.client.get(reverse('app_loteria:listar_numeros'),
                                  {'number': "'; DROP TABLE app_loteria_numeroloteria; --"})
        self.assertEqual(response.status_code, 200)
        # La tabla debe seguir existiendo
        self.assertTrue(NumeroLoteria.objects.filter(number='123456').exists())

    def test_xss_en_formulario(self):
        """Formulario es seguro contra XSS"""
        payload = '<script>alert("xss")</script>'
        response = self.client.post(reverse('app_loteria:registrar_numero'),
                                   {'number': payload})
        # No debe crear registro con payload
        self.assertFalse(NumeroLoteria.objects.filter(number=payload).exists())

    def test_csrf_token_en_formulario(self):
        """Formulario incluye token CSRF"""
        response = self.client.get(reverse('app_loteria:registrar_numero'))
        self.assertContains(response, 'csrfmiddlewaretoken')

    def test_acceso_con_metodo_no_permitido(self):
        """POST a GET y GET a POST se manejan correctamente"""
        url = reverse('app_loteria:registrar_numero')
        
        # GET a formulario debe funcionar
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        
        # POST sin datos debe mostrar formulario
        response = self.client.post(url, {})
        self.assertEqual(response.status_code, 200)
