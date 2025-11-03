from django.urls import path
from .views import (RestaurantCreateView, MenuCreateView, TodayMenusView,
                    TodayMenuByRestaurantView)

app_name = "restaurants"

urlpatterns = [
    path('restaurants/', RestaurantCreateView.as_view(),
         name='create_restaurant'),
    path('restaurants/<int:restaurant_id>/menus/',
         MenuCreateView.as_view(), name='create_menu'),
    path('menus/today/', TodayMenusView.as_view(),
         name='today_menus'),
    path('restaurants/<int:restaurant_id>/menu/today/',
         TodayMenuByRestaurantView.as_view(), name='today_menu_by_restaurant')
]
