from django.contrib import admin

from django.contrib.admin import ModelAdmin, register, TabularInline, StackedInline

from .models import *

admin.site.site_header = "Sindicato de Transporte"
admin.site.site_title = "Sindicato de Transporte"
admin.site.index_title = "Bienvenido al Sistema"


@register(Casillero)
class CasilleroAdmin(ModelAdmin):
    list_display = ('estante', 'nombre', 'estado')
    list_display_links = ('estante', 'nombre',)
    search_fields = ['nombre', 'estante']
    ordering = ['estante', 'nombre']
    fieldsets = [
        ('', {'fields': [('estante', 'nombre', 'estado')]}),
    ]


@register(Estante)
class EstanteAdmin(ModelAdmin):
    list_display = ('nombre', 'oficina',)
    list_display_links = ('nombre',)
    search_fields = ['nombre', 'oficina']
    ordering = ['nombre']
    fieldsets = [
        ('', {'fields': [('nombre', 'oficina')]}),
    ]


@register(Guia)
class GuiaAdmin(ModelAdmin):
    list_display = (
    'fecha', 'hora', 'oficina', 'oficina_destino', 'poblacion_destino', 'remitente', 'remitente_celular', 'precio', 'descripcion')
    list_display_links = ('oficina',)
    search_fields = ['fecha', 'oficina']
    ordering = ['fecha']
    fieldsets = [
        ('', {'fields': [('fecha', 'hora', 'movil', 'secretaria')]}),
        ('Oficinas', {'fields': [('oficina', 'oficina_destino')]}),
        ('Poblacion', {'fields': [('poblacion_origen', 'poblacion_destino')]}),
        ('Encomienda', {'fields': [('precio', 'estado_pago', 'estado')]}),
        ('', {'fields': [('remitente', 'remitente_celular'), ('recibe', 'recibe_celular', 'recibe_direccion')]}),
        ('', {'fields': [('tipo_fragil', 'descripcion')]}),
        ('Almacen', {'fields': [('casillero_origen', 'casillero_destino')]}),
    ]





@register(Movil)
class MovilAdmin(ModelAdmin):
    list_display = ('socio', 'interno', 'marca', 'placa', 'color')
    list_display_links = ('socio', 'interno',)
    search_fields = ['interno', 'placa']
    ordering = ['interno', ]
    fieldsets = [
        ('', {'fields': [('socio', 'interno',)]}),
        ('', {'fields': [('placa', 'marca', 'color')]}),
    ]


@register(Oficina)
class OficinaAdmin(ModelAdmin):
    list_display = ('nombre', 'direccion', 'celular', 'telefono', 'poblacion', 'es_central')
    list_display_links = ('nombre', 'direccion')
    search_fields = ['nombre', 'direccion']
    ordering = ['poblacion']
    fieldsets = [
        ('Oficina', {'fields': [('nombre', 'poblacion', 'es_central')]}),
        ('Datos de contacto', {'fields': [('direccion',), ('celular', 'telefono'), ]}),
    ]


@register(Planilla)
class PlanillaAdmin(ModelAdmin):
    pass


@register(Poblacion)
class PoblacionAdmin(ModelAdmin):
    list_display = ('nombre', 'municipio',)
    list_display_links = ('nombre',)
    search_fields = ['nombre', 'municipio']
    ordering = ['nombre']
    fieldsets = [
        ('', {'fields': [('nombre', 'municipio')]}),
    ]


@register(Secretaria)
class SecretariaAdmin(ModelAdmin):
    list_display = ('nombres', 'apellidos', 'carnet', 'celular')
    list_display_links = ('nombres', 'apellidos',)
    search_fields = ['nombres', 'apellidos']
    ordering = ['apellidos', ]
    fieldsets = [
        ('', {'fields': [('nombres', 'apellidos')]}),
        ('', {'fields': [('carnet', 'celular')]}),
    ]


@register(Socio)
class SocioAdmin(ModelAdmin):
    list_display = ('nombres', 'apellidos', 'carnet', 'brebeth', 'celular')
    list_display_links = ('nombres', 'apellidos',)
    search_fields = ['nombres', 'apellidos']
    ordering = ['apellidos', ]
    fieldsets = [
        ('', {'fields': [('nombres', 'apellidos')]}),
        ('', {'fields': [('carnet', 'brebeth', 'celular',)]}),
    ]
