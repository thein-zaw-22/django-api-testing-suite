import pytest

from api.serializers import ProductSerializer


@pytest.mark.unit
def test_product_serializer_rejects_short_name():
    serializer = ProductSerializer(data={'name': 'A', 'price': '10.00'})

    assert serializer.is_valid() is False
    assert 'name' in serializer.errors


@pytest.mark.unit
def test_product_serializer_rejects_negative_price():
    serializer = ProductSerializer(data={'name': 'Valid Name', 'price': '-1.00'})

    assert serializer.is_valid() is False
    assert 'price' in serializer.errors


@pytest.mark.functional
@pytest.mark.django_db
def test_products_requires_auth(api_client):
    response = api_client.get('/api/products')

    assert response.status_code == 401
    assert 'detail' in response.json()


@pytest.mark.integration
@pytest.mark.django_db
def test_products_crud_flow(auth_client):
    create_resp = auth_client.post('/api/products', {'name': 'Pytest Product', 'price': '12.50'}, format='json')
    assert create_resp.status_code == 201

    created = create_resp.json()
    product_id = created['id']

    list_resp = auth_client.get('/api/products')
    assert list_resp.status_code == 200
    assert isinstance(list_resp.json(), list)

    detail_resp = auth_client.get(f'/api/products/{product_id}')
    assert detail_resp.status_code == 200
    assert detail_resp.json()['id'] == product_id

    put_resp = auth_client.put(
        f'/api/products/{product_id}',
        {'name': 'Updated Product', 'price': '99.99'},
        format='json',
    )
    assert put_resp.status_code == 200
    assert put_resp.json()['name'] == 'Updated Product'

    patch_resp = auth_client.patch(f'/api/products/{product_id}', {'price': '79.99'}, format='json')
    assert patch_resp.status_code == 200
    assert float(patch_resp.json()['price']) == 79.99

    delete_resp = auth_client.delete(f'/api/products/{product_id}')
    assert delete_resp.status_code == 204


@pytest.mark.functional
@pytest.mark.django_db
def test_products_validation_error(auth_client):
    response = auth_client.post('/api/products', {'price': '10.00'}, format='json')

    body = response.json()
    assert response.status_code == 400
    assert 'name' in body


@pytest.mark.functional
@pytest.mark.django_db
def test_products_not_found(auth_client):
    response = auth_client.get('/api/products/999999')

    assert response.status_code == 404
    assert 'detail' in response.json()
