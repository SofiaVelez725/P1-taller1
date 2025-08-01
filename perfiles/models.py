from django.db import models

from django.db import models

class Perfil(models.Model):
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField()
    calificacion = models.IntegerField(default=0)  # de 1 a 5

    def __str__(self):
        return self.nombre
