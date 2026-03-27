from django.urls import path
from rest_framework.urlpatterns import format_suffix_patterns
from cart import views

urlpatterns = [
    path('api/cart/',views.CartList.as_view(),name='cart-list'),
    path('api/cart/add/',views.AddToCart.as_view(),name='add-to-cart'),
    path('api/cart/delete/<int:pk>/',views.DeleteItemFromCart.as_view(),name='delete-from-cart'),
]

urlpatterns = format_suffix_patterns(urlpatterns)
