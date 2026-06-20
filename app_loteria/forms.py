from django import forms
from .models import NumeroLoteria


class RegistrarNumeroForm(forms.ModelForm):
    class Meta:
        model = NumeroLoteria
        fields = ['number']
        widgets = {
            'number': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ej: 123456'})
        }

    def clean_number(self):
        num = self.cleaned_data.get('number', '').strip()
        # The model validator will enforce format, but add normalization

        # RN-01: verificar unicidad (excluyendo la instancia actual en caso de update)
        from django.core.exceptions import ValidationError
        if num:
            qs = NumeroLoteria.objects.filter(number=num)
            if self.instance and self.instance.pk:
                qs = qs.exclude(pk=self.instance.pk)
            if qs.exists():
                raise ValidationError('El número de lotería ya existe en el sistema.')

        return num


class BusquedaNumeroForm(forms.Form):
    """Formulario para búsqueda de números (FA-01 de CU-04)"""
    number = forms.CharField(
        required=False,
        label='Número',
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Buscar por número...',
            'maxlength': '20'
        })
    )

