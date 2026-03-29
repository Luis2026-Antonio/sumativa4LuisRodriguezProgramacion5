

from django.db import models

class CityTemperature(models.Model):
    city = models.CharField(max_length=100, unique=True, verbose_name="Nombre de la Ciudad")
    temperature = models.DecimalField(max_digits=5, decimal_places=2, verbose_name="Temperatura (°C)")
    last_updated = models.DateTimeField(auto_now=True, verbose_name="Sincronizado el")

    class Meta:
        verbose_name = "Registro de Temperatura"
        verbose_name_plural = "Panel de Temperaturas"

    def __str__(self):
        return f"{self.city}: {self.temperature}°C"