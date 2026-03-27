from django.urls import path
from rest_framework.urlpatterns import format_suffix_patterns
from checkout import views

urlpatterns = [
    path('api/order/',views.PlaceOrder.as_view(),name='place-order'),
    path('api/order/history/',views.OrderHistory.as_view(),name='order-history'),
]

urlpatterns = format_suffix_patterns(urlpatterns)
