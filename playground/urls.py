from django.urls import path
from . import views
urlpatterns = [
    path('hello', views.hello_world, name='Playground'),
    path('hello2', views.HelloView.as_view(), name='Playground2')
]
