from django.contrib import admin
from .models import NumeroLoteria


@admin.register(NumeroLoteria)
class NumeroLoteriaAdmin(admin.ModelAdmin):
    list_display = ('number', 'created_at')
    search_fields = ('number',)
