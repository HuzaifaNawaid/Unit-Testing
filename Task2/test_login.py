import unittest
from login import validate_login

class LoginTests(unittest.TestCase):
    def test_login_multiple_data(self):
        test_data = [('admin','12345',True), ('admin','wrong',False),
                     ('user','12345',False), ('user','wrong',False),
                     ('','12345',False), ('admin','',False), ('','',False)]
        for username, password, expected in test_data:
            with self.subTest(username=username, password=password):
                self.assertEqual(validate_login(username, password), expected)

if __name__ == '__main__':
    unittest.main()
