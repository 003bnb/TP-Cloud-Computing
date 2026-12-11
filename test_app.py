import unittest
from app import PAGE


class TestApplication(unittest.TestCase):

    def test_page_contains_title(self):
        self.assertIn("Bienvenue dans notre application CI/CD", PAGE)

    def test_page_contains_deployment_message(self):
        self.assertIn("Jenkins et Docker", PAGE)

    def test_page_contains_operational_status(self):
        self.assertIn("Application opérationnelle", PAGE)


if __name__ == "__main__":
    unittest.main()
