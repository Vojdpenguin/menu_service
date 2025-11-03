import pytest
from rest_framework.test import APIClient
from django.urls import reverse
from employees.models import Employee, Vote
from restaurants.models import Restaurant, Menu
from django.utils.timezone import localdate


@pytest.fixture
def api_client():
    return APIClient()


@pytest.fixture
def create_employee(db):
    def make_employee(username="testuser", password="pass123", department="HR"):
        return Employee.objects.create_user(username=username, password=password,
                                            department=department)

    return make_employee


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
def test_employee_registration(api_client):
    url = reverse('employees:employee_register')
    data = {
        "username": "newuser",
        "email": "user@example.com",
        "password": "string",
        "department": "HR"
    }
    response = api_client.post(url, data, format='json')
    assert response.status_code == 201
    assert response.data['username'] == "newuser"
    assert response.data['department'] == "HR"


@pytest.mark.django_db
def test_jwt_authentication(api_client, create_employee):
    user = create_employee()
    url = reverse('employees:token_obtain_pair')
    data = {"username": user.username, "password": "pass123"}
    response = api_client.post(url, data, format='json')
    assert response.status_code == 200
    assert 'access' in response.data
    assert 'refresh' in response.data


@pytest.mark.django_db
def test_vote_create(api_client, create_employee, create_menu):
    user = create_employee()
    api_client.force_authenticate(user=user)

    menu = create_menu()
    url = reverse('employees:vote_create', args=[menu.id])
    response = api_client.post(url, {}, format='json')
    assert response.status_code == 201

    vote = Vote.objects.filter(menu=menu, employee=user).first()
    assert vote is not None
    assert vote.menu == menu
    assert vote.employee == user


@pytest.mark.django_db
def test_today_results(api_client, create_employee, create_menu):
    user = create_employee()
    api_client.force_authenticate(user=user)

    menu = create_menu()
    Vote.objects.create(employee=user, menu=menu)

    url = reverse('employees:today_results')
    response = api_client.get(url)
    assert response.status_code == 200
    assert len(response.data) >= 1
    assert response.data[0]['menu_id'] == menu.id
    assert response.data[0]['votes'] == 1
