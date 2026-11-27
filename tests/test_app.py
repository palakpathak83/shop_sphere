import unittest

from app import create_app


class ShopSphereTests(unittest.TestCase):
    def setUp(self):
        self.app = create_app({"TESTING": True, "SECRET_KEY": "test-secret"})
        self.client = self.app.test_client()

    def test_homepage_lists_products(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Wireless Headphones", response.data)

    def test_cart_add_remove_and_checkout(self):
        response = self.client.post("/add/1")
        self.assertEqual(response.status_code, 302)

        response = self.client.get("/cart")
        self.assertIn(b"Quantity: 1", response.data)
        self.assertIn("Total: ₹2499".encode(), response.data)

        self.client.post("/add/1")
        self.client.post("/remove/1")
        response = self.client.get("/cart")
        self.assertIn(b"Quantity: 1", response.data)

        response = self.client.post(
            "/checkout",
            data={"name": "Ada", "email": "ada@example.com", "address": "1 Main Street"},
        )
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Thank you, Ada!", response.data)
        self.assertEqual(self.client.get("/cart").status_code, 200)
        self.assertIn(b"Your cart is empty.", self.client.get("/cart").data)

    def test_checkout_rejects_empty_cart(self):
        response = self.client.post(
            "/checkout",
            data={"name": "Ada", "email": "ada@example.com", "address": "1 Main Street"},
        )
        self.assertEqual(response.status_code, 302)
        self.assertEqual(self.client.get("/healthz").json, {"status": "ok"})

    def test_checkout_rejects_invalid_email(self):
        self.client.post("/add/1")
        response = self.client.post(
            "/checkout",
            data={"name": "Ada", "email": "not-an-email", "address": "1 Main Street"},
        )
        self.assertEqual(response.status_code, 302)
        self.assertIn(b"Wireless Headphones", self.client.get("/cart").data)


if __name__ == "__main__":
    unittest.main()
