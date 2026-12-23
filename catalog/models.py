from django.db import models

from django.db import models


class Star(models.Model):
    hostname = models.CharField(max_length=100, unique=True)
    spectral_type = models.CharField(max_length=50, blank=True)
    effective_temperature_k = models.FloatField(null=True, blank=True)
    mass_solar = models.FloatField(null=True, blank=True)
    radius_solar = models.FloatField(null=True, blank=True)
    distance_pc = models.FloatField(null=True, blank=True)

    def __str__(self):
        return self.hostname


class Planet(models.Model):
    star = models.ForeignKey(Star, on_delete=models.CASCADE, related_name="planets")
    name = models.CharField(max_length=100, unique=True)
    discovery_year = models.PositiveIntegerField(null=True, blank=True)
    discovery_method = models.CharField(max_length=100, blank=True)
    orbital_period_days = models.FloatField(null=True, blank=True)
    semi_major_axis_au = models.FloatField(null=True, blank=True)
    mass_earth = models.FloatField(null=True, blank=True)
    radius_earth = models.FloatField(null=True, blank=True)
    equilibrium_temperature_k = models.FloatField(null=True, blank=True)
    insolation_flux_earth = models.FloatField(null=True, blank=True)

    def __str__(self):
        return self.name
