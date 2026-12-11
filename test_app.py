import unittest
from app import app

class TestStudentTaskManager(unittest.TestCase):

    def test_home_page(self):
        client = app.test_client()
        response = client.get("/")
        self.assertEqual(response.status_code, 200)

    def test_add_task(self):
        client = app.test_client()
        response = client.post(
            "/add",
            data={"task": "Python Assignment"}
        )
        self.assertEqual(response.status_code, 302)

if __name__ == "__main__":
    unittest.main(verbosity=2)