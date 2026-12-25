"""Module for growing corn crops."""

from farm.crop import Crop


class Corn(Crop):
    """Represent a corn crop."""

    def water(self):
        """Add 10 grains to the corn crop."""
        self.grains += 10
