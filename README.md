# Online statistics

Suppose workers process different chunks of one dataset and only need the global mean and variance. Averaging their variances is generally wrong. `OnlineStats` maintains Welford-style summaries that can merge the partitions without retaining their observations.

## Example

Python 3.10+, standard library:

```python
from online_stats import OnlineStats
west = OnlineStats().extend([1, 2])
east = OnlineStats().extend([3, 4])
west.merge(east)
print(west.count, west.mean, west.variance(), round(west.variance(sample=True), 4))
```

```text
4 2.5 1.25 1.6667
```

Each update and merge uses constant memory and time. The default variance is population variance; pass `sample=True` for the sample formula. Empty means and insufficient-data variances are `None`. Numeric overflow and rounding order remain possible with floats. This is not a quantile sampler or distributed synchronization mechanism.

```sh
python -m unittest -v
```

MIT.
