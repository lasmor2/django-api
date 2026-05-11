# from django.http import BadHeaderError
from re import L

from django.shortcuts import render
from django.core.cache import cache
from django.views.decorators.cache import cache_page
from django.utils.decorators import method_decorator
from rest_framework.views import APIView
# from templated_mail.mail import BaseEmailMessage
import requests
from rest_framework.response import Response
import logging


# Create your views here.
logger = logging.getLogger(__name__)


@cache_page(5 * 60)
def hello_world(request):
    logging.info('Calling')
    # try:
    #     message = BaseEmailMessage(
    #         template_name='email/hello.html',
    #         context={'name': 'lekan'}
    #     )
    #     message.send(['test@example.com'])
    # except BadHeaderError:
    #     pass
    try:
        response = requests.get('https://httpbin.org/delay/2', timeout=5)
        logger.info('loggin')
        data = response.json()
    except requests.exceptions.RequestException as e:
        logger.error(e, exc_info=True)
        data = {'error': 'Failed to fetch data'}
    return render(request, 'index.html', {'name': data})


class HelloView(APIView):
    @method_decorator(cache_page(5 * 60))
    def get(self, request):
        response = requests.get('https://httpbin.org/delay/2', timeout=5)
        data = response.json()
        return Response(data)
