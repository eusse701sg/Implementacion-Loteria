from django.db import models
from django.core.exceptions import ValidationError
import re


def validate_numero_format(value):
    # RN-02: número de lotería debe ser 6 dígitos numéricos
    if not re.fullmatch(r"\d{6}", value):
        raise ValidationError('El número debe contener exactamente 6 dígitos.')


class NumeroLoteria(models.Model):
    number = models.CharField(max_length=20, unique=True, validators=[validate_numero_format])
    created_at = models.DateTimeField(auto_now_add=True)

    def clean(self):
        validate_numero_format(self.number)

    def __str__(self):
        return self.number
