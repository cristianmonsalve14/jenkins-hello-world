import unittest
from app import saludar

class TestApp(unittest.TestCase):
    def test_saludo_default(self):
        self.assertEqual(saludar(), "Hello, DevSecOps!")

    def test_saludo_personalizado(self):
        self.assertEqual(saludar("TechSolutions"), "Hello, TechSolutions!")

if __name__ == "__main__":
    unittest.main()