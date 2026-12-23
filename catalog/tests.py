from django.test import TestCase

from django.test import TestCase

from .models import Planet, Star


class PlanetModelTest(TestCase):
    def setUp(self):
        self.star = Star.objects.create(hostname="TRAPPIST-1")
        self.planet = Planet.objects.create(star=self.star, name="TRAPPIST-1 e")

    def test_str_returns_name(self):
        self.assertEqual(str(self.planet), "TRAPPIST-1 e")

    def test_star_lists_its_planets(self):
        self.assertIn(self.planet, self.star.planets.all())

    def test_deleting_star_deletes_planets(self):
        self.star.delete()
        self.assertEqual(Planet.objects.count(), 0)
