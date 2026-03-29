# temperatures/views.py
from rest_framework import viewsets
from .models import CityTemperature
from .serializers import CityTemperatureSerializer

class CityTemperatureViewSet(viewsets.ModelViewSet):
    """
    ### Instrucciones:
    1. Dale a **'Try it out'** en cualquier método.
    2. Llena los campos de texto (Ciudad y Temperatura).
    3. Dale a **'Execute'** para aplicar los cambios.
    """
    queryset = CityTemperature.objects.all()
    serializer_class = CityTemperatureSerializer