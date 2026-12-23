from unittest import TestCase
from lab.audit import audit
from lab.dataset import load


class DataTests(TestCase):
    def test_reference(self):
        self.assertEqual(audit()["rows"], 27)

    def test_control(self):
        d = load()
        self.assertEqual(
            audit()["differences"], dict(tons=2, new_tons=2, feddan=0, new_feddan=0)
        )
