import os
import random
import time

from locust import HttpUser, between, task


class APIUser(HttpUser):
    wait_time = between(1, 3)

    def on_start(self):
        self.username = os.getenv('DEMO_USERNAME', 'demo')
        self.password = os.getenv('DEMO_PASSWORD', 'demo123')
        self.access_token = None
        self.refresh_token = None
        self.created_product_ids = []
        self._login()

    def _auth_headers(self):
        if not self.access_token:
            return {}
        return {'Authorization': f'Bearer {self.access_token}'}

    def _login(self):
        payload = {'username': self.username, 'password': self.password}
        with self.client.post('/api/auth/login', json=payload, name='auth_login', catch_response=True) as response:
            if response.status_code == 200:
                data = response.json()
                self.access_token = data.get('access')
                self.refresh_token = data.get('refresh')
                if self.access_token and self.refresh_token:
                    response.success()
                else:
                    response.failure('Missing JWT tokens in login response')
            else:
                response.failure(f'Login failed with {response.status_code}')

    def _refresh(self):
        if not self.refresh_token:
            self._login()
            return

        with self.client.post('/api/auth/refresh', json={'refresh': self.refresh_token}, name='auth_refresh', catch_response=True) as response:
            if response.status_code == 200 and response.json().get('access'):
                self.access_token = response.json()['access']
                response.success()
            else:
                response.failure(f'Refresh failed with {response.status_code}')
                self._login()

    @task(3)
    def health(self):
        self.client.get('/api/health', name='health')

    @task(4)
    def products_list(self):
        headers = self._auth_headers()
        with self.client.get('/api/products', headers=headers, name='products_list', catch_response=True) as response:
            if response.status_code == 401:
                response.failure('Unauthorized list request, refreshing token')
                self._refresh()
            elif response.status_code == 200:
                response.success()
            else:
                response.failure(f'Unexpected status: {response.status_code}')

    @task(2)
    def products_create_update_delete(self):
        headers = self._auth_headers()
        product_name = f'Locust Product {int(time.time() * 1000)}-{random.randint(1000, 9999)}'
        price = round(random.uniform(1, 300), 2)

        with self.client.post('/api/products', json={'name': product_name, 'price': price}, headers=headers, name='products_create', catch_response=True) as create_resp:
            if create_resp.status_code != 201:
                if create_resp.status_code == 401:
                    self._refresh()
                create_resp.failure(f'Create failed: {create_resp.status_code}')
                return
            product_id = create_resp.json().get('id')
            if not product_id:
                create_resp.failure('Create response missing id')
                return
            create_resp.success()
            self.created_product_ids.append(product_id)

        with self.client.patch(
            f'/api/products/{product_id}',
            json={'price': round(price + 1.25, 2)},
            headers=self._auth_headers(),
            name='products_patch',
            catch_response=True,
        ) as patch_resp:
            if patch_resp.status_code == 200:
                patch_resp.success()
            else:
                patch_resp.failure(f'Patch failed: {patch_resp.status_code}')

        with self.client.delete(
            f'/api/products/{product_id}',
            headers=self._auth_headers(),
            name='products_delete',
            catch_response=True,
        ) as del_resp:
            if del_resp.status_code == 204:
                del_resp.success()
            else:
                del_resp.failure(f'Delete failed: {del_resp.status_code}')

    def on_stop(self):
        headers = self._auth_headers()
        for product_id in self.created_product_ids[-20:]:
            with self.client.delete(
                f'/api/products/{product_id}',
                headers=headers,
                name='cleanup_delete',
                catch_response=True,
            ) as cleanup_resp:
                if cleanup_resp.status_code in (204, 404):
                    cleanup_resp.success()
                else:
                    cleanup_resp.failure(f'Cleanup delete failed: {cleanup_resp.status_code}')
