from django.db import models

# Create your models here.

class Cultivo(models.Model):
    nombre = models.CharField(max_length=100) # Ej: "Maíz"
    fecha_siembra = models.DateField()
    
    def __str__(self):
        return self.nombre