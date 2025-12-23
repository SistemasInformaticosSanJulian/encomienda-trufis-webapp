from django.db import models
from django.utils import timezone

class Casillero(models.Model):
    nombre = models.CharField(max_length=15)
    estado = models.CharField(max_length=1)
    estante = models.ForeignKey('Estante', models.DO_NOTHING)

    def __str__(self):
        return "%s | %s" % (self.nombre, self.estante)

    class Meta:
        managed = False
        db_table = 'casillero'


class Estante(models.Model):
    nombre = models.CharField(max_length=25, blank=True, null=True)
    oficina = models.ForeignKey('Oficina', models.DO_NOTHING)

    def __str__(self):
        return "%s | %s" % (self.nombre, self.oficina)

    class Meta:
        managed = False
        db_table = 'estante'


class Guia(models.Model):
    ESTADO_PAGOS = [
        ('C', 'Cancelado'),
        ('P', 'Por pagar')
    ]

    ESTADOS = [
        ('A', 'Almacen'),
        ('S', 'Enviado'),
        ('E', 'Entregado'),
    ]

    TIPOS = [
        ('F', 'Fragil'),
        ('P', 'Peligroso'),
        ('N', 'Normal'),
        ('R', 'Perishables'),
        ('A', 'Alimentos')
    ]

    fecha = models.DateField(default=timezone.now())
    remitente = models.CharField(max_length=75)
    remitente_celular = models.CharField(max_length=10, blank=True, null=True)
    recibe = models.CharField(max_length=75)
    recibe_direccion = models.CharField(max_length=100, blank=True, null=True)
    recibe_celular = models.CharField(max_length=10, blank=True, null=True)
    precio = models.IntegerField()
    descripcion = models.TextField(max_length=150)
    tipo_fragil = models.CharField(max_length=1, choices=TIPOS, default='N')
    hora = models.TimeField(default=timezone.now())
    estado = models.CharField(max_length=1, choices=ESTADOS, default='S')
    estado_pago = models.CharField(max_length=1, choices=ESTADO_PAGOS, default='C')
    movil = models.ForeignKey('Movil', models.DO_NOTHING)
    oficina = models.ForeignKey('Oficina', models.DO_NOTHING)
    oficina_destino = models.ForeignKey('Oficina', models.DO_NOTHING, related_name='guia_oficina_destino_set',
                                        blank=True, null=True)
    secretaria = models.ForeignKey('Secretaria', models.DO_NOTHING)
    poblacion_origen = models.ForeignKey('Poblacion', models.DO_NOTHING, blank=True, null=True)
    poblacion_destino = models.ForeignKey('Poblacion', models.DO_NOTHING, related_name='guia_poblacion_destino_set', blank=True, null=True)
    casillero_origen = models.ForeignKey(Casillero, models.DO_NOTHING, blank=True, null=True)
    casillero_destino = models.ForeignKey(Casillero, models.DO_NOTHING, related_name='guia_casillero_destino_set',
                                          blank=True, null=True)

    def __str__(self):
        return "%s %s %s" % (self.fecha, self.hora, self.movil)

    class Meta:
        managed = False
        db_table = 'guia'


class Movil(models.Model):
    interno = models.CharField(max_length=3)
    marca = models.CharField(max_length=30)
    placa = models.CharField(max_length=10)
    color = models.CharField(max_length=20)
    socio = models.ForeignKey('Socio', models.DO_NOTHING)

    def __str__(self):
        return "%s %s" % (self.interno, self.socio)

    class Meta:
        managed = False
        db_table = 'movil'


class Oficina(models.Model):
    nombre = models.CharField(max_length=30)
    es_central = models.BooleanField()
    direccion = models.CharField(max_length=30)
    celular = models.CharField(max_length=10)
    telefono = models.CharField(max_length=15, blank=True, null=True)
    poblacion = models.ForeignKey('Poblacion', models.DO_NOTHING)

    def __str__(self):
        return "%s" % (self.nombre)

    class Meta:
        managed = False
        db_table = 'oficina'


class Planilla(models.Model):
    nombre = models.CharField(max_length=75)
    carnet = models.CharField(max_length=10)
    fecha = models.DateField()
    hora = models.TimeField()
    guia = models.ForeignKey(Guia, models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = 'planilla'


class Poblacion(models.Model):
    nombre = models.CharField(max_length=50)
    municipio = models.CharField(max_length=50)

    def __str__(self):
        return "%s - %s" % (self.municipio, self.nombre)

    class Meta:
        managed = False
        db_table = 'poblacion'


class Secretaria(models.Model):
    nombres = models.CharField(max_length=35)
    apellidos = models.CharField(max_length=35)
    carnet = models.CharField(max_length=15)
    celular = models.CharField(max_length=10)

    def __str__(self):
        return "%s %s" % (self.nombres, self.apellidos)

    class Meta:
        managed = False
        db_table = 'secretaria'


class Socio(models.Model):
    nombres = models.CharField(max_length=35)
    apellidos = models.CharField(max_length=35)
    carnet = models.CharField(max_length=15)
    brebeth = models.CharField(max_length=20)
    celular = models.CharField(max_length=10)

    def __str__(self):
        return "%s %s" % (self.nombres, self.apellidos)

    class Meta:
        managed = False
        db_table = 'socio'
