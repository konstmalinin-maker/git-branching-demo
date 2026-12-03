import unittest

from auth import login


class LoginTest(unittest.TestCase):
    def test_admin_can_log_in(self):
        self.assertEqual(login("admin", "secret123"), "Login successful")

    def test_wrong_credentials_denied(self):
        self.assertEqual(login("guest", "secret"), "Access denied")
        self.assertEqual(login("admin", "incorrect"), "Access denied")
        self.assertEqual(login("admin", "secret"), "Access denied")
