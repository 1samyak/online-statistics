"""Mergeable online numeric statistics."""
from math import isfinite, sqrt


class OnlineStats:
    """Mutable accumulator; empty statistics are None."""

    def __init__(self):
        self.count = 0
        self.mean = None
        self._m2 = 0.0

    def add(self, value):
        x = float(value)
        if not isfinite(x):
            raise ValueError("observation must be finite")
        if not self.count:
            self.mean = x
            self.count = 1
            return self
        n = self.count + 1
        delta = x - self.mean
        new_mean = self.mean + delta / n
        self._m2 += delta * (x - new_mean)
        self.mean = new_mean
        self.count = n
        return self

    def extend(self, values):
        for value in values:
            self.add(value)
        return self

    def merge(self, other):
        """Merge another accumulator in place; returns self."""
        if other is self:
            raise ValueError("cannot merge an accumulator with itself")
        if not other.count:
            return self
        if not self.count:
            self.count, self.mean, self._m2 = other.count, other.mean, other._m2
            return self
        total = self.count + other.count
        delta = other.mean - self.mean
        self._m2 += other._m2 + delta * delta * self.count * other.count / total
        self.mean += delta * other.count / total
        self.count = total
        return self

    def variance(self, *, sample=False):
        if self.count <= int(sample):
            return None
        return max(0.0, self._m2 / (self.count - int(sample)))

    def stddev(self, *, sample=False):
        value = self.variance(sample=sample)
        return None if value is None else sqrt(value)
