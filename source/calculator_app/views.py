import json
from http import HTTPStatus

from django.http import HttpResponse
from django.http.response import HttpResponseNotAllowed, JsonResponse
from django.shortcuts import render
from django.views import View
from django.views.decorators.csrf import ensure_csrf_cookie
from calculator_app.validators import body_validator


# Create your views here.
@ensure_csrf_cookie
def get_token_view(request, *args, **kwargs):
    if request.method == 'GET':
        return HttpResponse()
    return HttpResponseNotAllowed('Only GET request are allowed')



class CalculatorAddView(View):
    def post(self, request, *args, **kwargs):
        try:
            a, b = body_validator(request.body).values()
            return JsonResponse({'answer': round(a + b, 3)}, status=HTTPStatus.OK)
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=HTTPStatus.BAD_REQUEST)



class CalculatorSubtractView(View):
    def post(self, request, *args, **kwargs):
        try:
            a, b = body_validator(request.body).values()
            return JsonResponse({'answer': round(a - b, 3)}, status=HTTPStatus.OK)
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=HTTPStatus.BAD_REQUEST)



class CalculatorMultiplyView(View):
    def post(self, request, *args, **kwargs):
        try:
            a, b = body_validator(request.body).values()
            return JsonResponse({'answer': round(a * b, 3)}, status=HTTPStatus.OK)
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=HTTPStatus.BAD_REQUEST)



class CalculatorDivideView(View):
    def post(self, request, *args, **kwargs):
        try:
            a, b = body_validator(request.body).values()
            if b == 0:
                return JsonResponse({'error': 'Division by zero!'}, status=HTTPStatus.BAD_REQUEST)
            return JsonResponse({'answer': round(a / b, 3)}, status=HTTPStatus.OK)
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=HTTPStatus.BAD_REQUEST)
