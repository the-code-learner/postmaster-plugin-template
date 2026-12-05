import unittest
from hello_plugin import greet

class HelloPluginTests(unittest.TestCase):
    def test_safely_returns_greeting(self):
        self.assertEqual(greet("Ada")["greeting"], "Hello, Ada!")
    def test_rejects_bad_inputs(self):
        with self.assertRaises(ValueError): greet("")
        with self.assertRaises(ValueError): greet("x"*81)
if __name__ == "__main__": unittest.main()
