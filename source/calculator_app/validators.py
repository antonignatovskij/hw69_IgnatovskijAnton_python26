import json

from django.http import JsonResponse

class CalculationError(Exception):
    pass


def body_validator(data):
    data = json.loads(data)
    if not data:
        raise CalculationError('Missing data')
    elif len(data) != 2:
        raise CalculationError('Invalid amount of data')
    elif any(type(i) not in (int, float) for i in data.values()):
        raise CalculationError('Invalid type of data')
    return data
