from django.urls import path
from . import views

app_name = 'reservations'

urlpatterns = [
    path('', views.ReservationListView.as_view(), name='reservation_list'),
    path('create/', views.ReservationCreateView.as_view(), name='reservation_create'),
]
