import pytest


@pytest.mark.functional
@pytest.mark.django_db
def test_login_success_returns_tokens(api_client, user):
    response = api_client.post(
        '/api/auth/login',
        {'username': 'demo', 'password': 'demo123'},
        format='json',
    )

    body = response.json()
    assert response.status_code == 200
    assert 'access' in body
    assert 'refresh' in body
    assert isinstance(body['access'], str)
    assert isinstance(body['refresh'], str)


@pytest.mark.functional
@pytest.mark.django_db
def test_login_invalid_credentials_returns_401(api_client, user):
    response = api_client.post(
        '/api/auth/login',
        {'username': 'demo', 'password': 'wrong-pass'},
        format='json',
    )

    body = response.json()
    assert response.status_code == 401
    assert 'detail' in body


@pytest.mark.integration
@pytest.mark.django_db
def test_refresh_returns_new_access(api_client, auth_tokens):
    response = api_client.post('/api/auth/refresh', {'refresh': auth_tokens['refresh']}, format='json')

    body = response.json()
    assert response.status_code == 200
    assert 'access' in body
    assert isinstance(body['access'], str)
