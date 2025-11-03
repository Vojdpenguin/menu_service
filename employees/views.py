from rest_framework import generics, permissions
from rest_framework.response import Response
from rest_framework.generics import GenericAPIView
from django.utils.timezone import now
from .models import Employee
from restaurants.models import Menu
from .serializers import (
    EmployeeRegisterSerializer,
    VoteSerializer
)


class EmployeeRegisterView(generics.CreateAPIView):
    queryset = Employee.objects.all()
    serializer_class = EmployeeRegisterSerializer
    permission_classes = [permissions.AllowAny]


class VoteCreateView(generics.CreateAPIView):
    serializer_class = VoteSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_serializer_context(self):
        context = super().get_serializer_context()
        context['request'] = self.request
        # передаємо menu у context
        menu_id = self.kwargs.get('menu_id')
        from restaurants.models import Menu
        context['menu'] = Menu.objects.get(id=menu_id)
        return context

    def perform_create(self, serializer):
        serializer.save(employee=self.request.user)


class TodayResultsView(GenericAPIView):
    permission_classes = [permissions.IsAuthenticated]
    serializer_class = VoteSerializer

    def get(self, request):
        today = now().date()
        menus_today = Menu.objects.filter(date=today)
        results = []

        for menu in menus_today:
            votes_count = menu.votes.count()
            results.append({
                "menu_id": menu.id,
                "restaurant": menu.restaurant.name,
                "date": menu.date,
                "votes": votes_count,
                "items": menu.items
            })
        return Response(results)
