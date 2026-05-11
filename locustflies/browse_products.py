from locust import HttpUser, between, task
from random import randint


class WebsiteUser(HttpUser):
    wait_time = between(1, 5)

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.cart_id = None
        # Disable CSRF for API testing
        self.client.headers['X-CSRFToken'] = 'dummy'

    @task(2)
    def view_products(self):
        collection_id = randint(2, 6)
        self.client.get(
            f'/store/products/?collection_id={collection_id}', name='/store/products')

    @task(4)
    def view_product(self):
        product_id = randint(1, 1000)
        self.client.get(
            f'/store/products/{product_id}/', name='/store/products/:id')

    @task(1)
    def add_to_cart(self):
        if self.cart_id is None:
            return
        product_id = randint(1, 10)
        self.client.post(
            f'/store/carts/{self.cart_id}/items/', name='/store/carts/:id',
            json={'product_id': product_id, 'quantity': 1}
        )

    def on_start(self):
        response = self.client.post('/store/carts/')
        if response.status_code == 201:
            result = response.json()
            self.cart_id = result['id']
        else:
            print(
                f"Failed to create cart. Status: {response.status_code}, Response: {response.text}")
            self.cart_id = None

    @task
    def say_hello(self):
        self.client.get('/playground/hello/')
