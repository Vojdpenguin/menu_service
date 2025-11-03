from rest_framework import serializers
from .models import Restaurant, Menu


class RestaurantSerializer(serializers.ModelSerializer):
    class Meta:
        model = Restaurant
        fields = ['id', 'name', 'address', 'created_at']


class MenuSerializer(serializers.ModelSerializer):
    restaurant = serializers.PrimaryKeyRelatedField(queryset=Restaurant.objects.all())

    class Meta:
        model = Menu
        fields = ['id', 'restaurant', 'date', 'items', 'created_at']

    def validate(self, data):
        restaurant = data['restaurant']
        date = data['date']
        if Menu.objects.filter(restaurant=restaurant, date=date).exists():
            raise serializers.ValidationError("Menu for this restaurant and "
                                              "date already exists.")
        return data
