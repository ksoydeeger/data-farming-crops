"""Base module for farming crops."""


class Crop:
    """Represent a generic crop."""

    def __init__(self):
        self.grains = 0

    def ripe(self):
        """Return whether the crop is ripe."""
        return self.grains >= 15
