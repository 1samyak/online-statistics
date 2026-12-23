# Online Statistics

Numerically stable one-pass mean and variance using Welford updates, with mergeable summaries for partitioned data.

## Use

Python 3.10+; no external dependencies. From this directory:

```python
from online_stats import OnlineStats

left = OnlineStats().extend([1, 2])
right = OnlineStats().extend([3, 4])
left.merge(right)
assert left.count == 4
assert left.mean == 2.5
assert left.variance() == 1.25
```

## Tests

```sh
python -m unittest -v
```

## Design and limitations

Updates and merges use constant memory and time. The accumulator stores floating-point values; extreme magnitudes can overflow, and merge order can introduce rounding differences. Empty means and variances with insufficient observations return None. Sample variance uses n-1. This is not a quantile estimator or distributed synchronization primitive.

## License

MIT.
