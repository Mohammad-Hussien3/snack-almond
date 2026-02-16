from django.shortcuts import render
from rest_framework.generics import ListAPIView , CreateAPIView , RetrieveUpdateDestroyAPIView
from .models import Order , OrderItem
from .serializers import OrderSerializer , OrderItemSerializer
# Create your views here.

class OrderListView(ListAPIView):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer

class OrderCreatView(CreateAPIView):
    queryset = Order.objects.all()
    serializer_class =OrderSerializer

class OrderDetailView(RetrieveUpdateDestroyAPIView):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer