from rest_framework import generics, permissions
from rest_framework.response import Response
from rest_framework.generics import GenericAPIView
from django.utils.timezone import now
from restaurants.models import Menu, Restaurant
from .serializers import (
    MenuSerializer,
    RestaurantSerializer
)


class RestaurantCreateView(generics.CreateAPIView):
    queryset = Restaurant.objects.all()
    serializer_class = RestaurantSerializer
    permission_classes = [permissions.IsAuthenticated]


class MenuCreateView(generics.CreateAPIView):
    queryset = Menu.objects.all()
    serializer_class = MenuSerializer
    permission_classes = [permissions.IsAuthenticated]


class TodayMenusView(GenericAPIView):
    permission_classes = [permissions.IsAuthenticated]
    serializer_class = MenuSerializer

    def get(self, request):
        today = now().date()
        menus = Menu.objects.filter(date=today)
        serializer = self.get_serializer(menus, many=True)
        return Response(serializer.data)


class TodayMenuByRestaurantView(GenericAPIView):
    permission_classes = [permissions.IsAuthenticated]
    serializer_class = MenuSerializer

    def get(self, request, restaurant_id):
        today = now().date()
        try:
            menu = Menu.objects.get(restaurant_id=restaurant_id, date=today)
        except Menu.DoesNotExist:
            return Response({"detail": "Menu not found for today."}, status=404)
        serializer = self.get_serializer(menu)
        return Response(serializer.data)
