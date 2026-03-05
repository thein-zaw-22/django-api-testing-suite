import os
import random
import time
import csv
from itertools import cycle

from locust import HttpUser, between, task


def _load_products_csv(path='postman/data/products.csv'):
    rows = []
    if not os.path.exists(path):
        return rows
    with open(path, newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            if not row.get('name'):
                continue
            rows.append(
                {
                    'name': row.get('name', '').strip(),
                    'price': float(row.get('price', 0) or 0),
                }
            )
    return rows


CSV_PRODUCTS = _load_products_csv()


class APIUser(HttpUser):
    wait_time = between(1, 3)

    def on_start(self):
        self.username = os.getenv('DEMO_USERNAME', 'demo')
        self.password = os.getenv('DEMO_PASSWORD', 'demo123')
        self.access_token = None
        self.refresh_token = None
        self.created_product_ids = []
        self.csv_product_iter = cycle(CSV_PRODUCTS) if CSV_PRODUCTS else None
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

    @task(3)
    def products_csv_import_download(self):
        if not self.csv_product_iter:
            return

        row = next(self.csv_product_iter)
        headers = self._auth_headers()
        product_name = f"{row['name']} {int(time.time() * 1000)}-{random.randint(100, 999)}"
        price = round(float(row['price']), 2)

        with self.client.post(
            '/api/products',
            json={'name': product_name, 'price': price},
            headers=headers,
            name='products_csv_create',
            catch_response=True,
        ) as create_resp:
            if create_resp.status_code != 201:
                if create_resp.status_code == 401:
                    self._refresh()
                create_resp.failure(f'CSV create failed: {create_resp.status_code}')
                return
            try:
                created = create_resp.json()
            except Exception:
                create_resp.failure('CSV create response is not valid JSON')
                return

            product_id = created.get('id')
            if not product_id:
                create_resp.failure('CSV create response missing id')
                return
            self.created_product_ids.append(product_id)

            if created.get('name') != product_name:
                create_resp.failure('CSV create name mismatch')
                return
            if round(float(created.get('price', 0)), 2) != price:
                create_resp.failure('CSV create price mismatch')
                return
            create_resp.success()

        with self.client.get(
            f'/api/products/{product_id}',
            headers=self._auth_headers(),
            name='products_csv_download',
            catch_response=True,
        ) as get_resp:
            if get_resp.status_code != 200:
                get_resp.failure(f'CSV download failed: {get_resp.status_code}')
                return
            try:
                downloaded = get_resp.json()
            except Exception:
                get_resp.failure('CSV download response is not valid JSON')
                return

            if downloaded.get('id') != product_id:
                get_resp.failure('CSV download id mismatch')
                return
            if downloaded.get('name') != product_name:
                get_resp.failure('CSV download name mismatch')
                return
            if round(float(downloaded.get('price', 0)), 2) != price:
                get_resp.failure('CSV download price mismatch')
                return
            get_resp.success()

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
