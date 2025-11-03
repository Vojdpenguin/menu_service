import pytest
from rest_framework.test import APIClient
from django.urls import reverse
from restaurants.models import Restaurant, Menu
from django.utils.timezone import localdate


@pytest.fixture
def api_client():
    return APIClient()


@pytest.fixture
def create_restaurant(db):
    def make_restaurant(name="Test Restaurant"):
        return Restaurant.objects.create(name=name)

    return make_restaurant


@pytest.fixture
def create_menu(db, create_restaurant):
    def make_menu(restaurant=None, date=None, items=None):
        if restaurant is None:
            restaurant = create_restaurant()
        if date is None:
            date = localdate()
        if items is None:
            items = {"soup": "Tomato", "main": "Chicken"}
        return Menu.objects.create(restaurant=restaurant, date=date, items=items)

    return make_menu


@pytest.mark.django_db
def test_create_restaurant(api_client):
    url = reverse('restaurants:create_restaurant')
    data = {"name": "New Restaurant"}
    response = api_client.post(url, data, format='json')
    assert response.status_code == 401


@pytest.mark.django_db
def test_create_menu(api_client, create_restaurant, django_user_model):
    user = django_user_model.objects.create_user(username="user", password="pass")
    api_client.force_authenticate(user=user)

    restaurant = create_restaurant()
    url = reverse('restaurants:create_menu', args=[restaurant.id])
    data = {
        "restaurant": restaurant.id,
        "date": str(localdate()),
        "items": {"soup": "Pumpkin", "main": "Fish"}
    }
    response = api_client.post(url, data, format='json')
    assert response.status_code == 201
    assert response.data['restaurant'] == restaurant.id


@pytest.mark.django_db
def test_today_menus(api_client, create_menu, django_user_model):
    user = django_user_model.objects.create_user(username="user2", password="pass")
    api_client.force_authenticate(user=user)

    menu = create_menu()
    url = reverse('restaurants:today_menus')
    response = api_client.get(url)
    assert response.status_code == 200
    assert len(response.data) >= 1
    assert response.data[0]['restaurant'] == menu.restaurant.id


@pytest.mark.django_db
def test_today_menu_by_restaurant(api_client, create_menu, django_user_model):
    user = django_user_model.objects.create_user(username="user3", password="pass")
    api_client.force_authenticate(user=user)

    menu = create_menu()
    url = reverse('restaurants:today_menu_by_restaurant', args=[menu.restaurant.id])
    response = api_client.get(url)
    assert response.status_code == 200
    assert response.data['restaurant'] == menu.restaurant.id

    url_invalid = reverse('restaurants:today_menu_by_restaurant', args=[999])
    response_invalid = api_client.get(url_invalid)
    assert response_invalid.status_code == 404
