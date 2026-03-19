import unittest

from RobotsTxt_TheHunterDog.main import initRobotsTxt

from src.RobotsTxt_TheHunterDog import make_get_request


class BasicTest(unittest.TestCase):
    def setUp(self):
        initRobotsTxt("Googlebot", robots_txt_url = "https://www.google.com/robots.txt")

    def test_request_disallowed(self):
        self.assertRaises(Exception, make_get_request, "https://www.google.com/search?q=test", "Googlebot")


if __name__ == '__main__':
    unittest.main()
