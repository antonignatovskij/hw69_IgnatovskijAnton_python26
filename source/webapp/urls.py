from django.urls import path
from webapp.views import (
    ClientForCalculator
)

urlpatterns = [
    path('', ClientForCalculator.as_view(), name='add'),
]