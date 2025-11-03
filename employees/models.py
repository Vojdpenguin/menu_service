from django.contrib.auth.models import AbstractUser
from django.db import models
from restaurants.models import Menu


class Employee(AbstractUser):
    department = models.CharField(max_length=100, blank=True)

    def __str__(self):
        return self.username


class Vote(models.Model):
    employee = models.ForeignKey(Employee, on_delete=models.CASCADE,
                                 related_name="votes")
    menu = models.ForeignKey(Menu, on_delete=models.CASCADE,
                             related_name="votes")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('employee', 'menu')

    def __str__(self):
        return (f"{self.employee.username} -> {self.menu.restaurant.name} "
                f"({self.menu.date})")
