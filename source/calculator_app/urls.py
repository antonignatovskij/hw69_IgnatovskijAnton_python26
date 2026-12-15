from django.urls import path
from calculator_app.views import (
    CalculatorAddView,
    CalculatorDivideView,
    CalculatorSubtractView,
    CalculatorMultiplyView,
    get_token_view,
)

urlpatterns = [
    path('add/', CalculatorAddView.as_view(), name='add'),
    path('divide/', CalculatorDivideView.as_view(), name='divide'),
    path('subtract/', CalculatorSubtractView.as_view(), name='subtract'),
    path('multiply/', CalculatorMultiplyView.as_view(), name='multiply'),
    path('get_token/', get_token_view, name='get_token'),
]