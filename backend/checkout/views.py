from rest_framework import generics
from checkout.models import Order
from checkout.serializer import OrderSerializer
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.authentication import TokenAuthentication
from cart.models import Cart
from django.contrib.sessions.models import Session

class PlaceOrder(generics.CreateAPIView):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer
    permission_classes = (IsAuthenticated,)
    authentication_classes = (TokenAuthentication,)

    def post(self, request, *args, **kwargs):
        serializer = self.serializer_class(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        session_key = request.session.session_key
        Cart.objects.all().filter(session_id=session_key).update(session_id='')
        Session.objects.get(pk=session_key).delete()
        return Response(serializer.data)
    
class OrderHistory(generics.ListAPIView):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer
    permission_classes = (IsAuthenticated,)
    authentication_classes = (TokenAuthentication,)
