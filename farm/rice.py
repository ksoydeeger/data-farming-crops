"""Module for growing rice crops."""

from farm.crop import Crop


class Rice(Crop):
    """Represent a rice crop."""

    def water(self):
        """Add 5 grains to the rice crop."""
        self.grains += 5

    def transplant(self):
        """Add 10 grains to the rice crop."""
        self.grains += 10
