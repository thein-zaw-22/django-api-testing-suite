import pytest
from rest_framework.test import APIClient


@pytest.fixture
def api_client():
    return APIClient()


@pytest.fixture
def user(django_user_model):
    return django_user_model.objects.create_user(username='demo', password='demo123')


@pytest.fixture
def auth_tokens(api_client, user):
    response = api_client.post(
        '/api/auth/login',
        {'username': 'demo', 'password': 'demo123'},
        format='json',
    )
    assert response.status_code == 200
    return response.json()


@pytest.fixture
def auth_client(api_client, auth_tokens):
    api_client.credentials(HTTP_AUTHORIZATION=f"Bearer {auth_tokens['access']}")
    return api_client
