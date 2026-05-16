from django.urls import path
from . import views

urlpatterns = [
    path('', views.show_event_register, name='create_event'),
    path('event-success/', views.post_event_register, name='event_success')
]