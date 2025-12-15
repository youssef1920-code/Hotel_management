from django.urls import path
from . import views

app_name = 'payments'

urlpatterns = [
    path('', views.PaymentListView.as_view(), name='payment_list'),
    path('pay/<int:pk>/', views.MakePaymentView.as_view(), name='make_payment'),
]
