import unittest
from app import app, items

class AppTests(unittest.TestCase):
    def setUp(self):
        app.config["TESTING"] = True
        self.client = app.test_client()
        items.clear()

    def test_home(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)

    def test_add_and_list_item(self):
        response = self.client.post("/items", json={"name": "tej"})
        self.assertEqual(response.status_code, 201)
        self.assertEqual(self.client.get("/items").json, [{"name": "tej"}])

    def test_reject_empty_name(self):
        response = self.client.post("/items", json={"name": ""})
        self.assertEqual(response.status_code, 400)

if __name__ == "__main__":
    unittest.main()
