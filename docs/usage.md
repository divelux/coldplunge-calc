# Python and command line

## Install

```bash
conda install -c divelux coldplunge-calc
# or, straight from the repository
pip install git+https://github.com/divelux/coldplunge-calc
```

Python 3.8 or newer. No other packages.

## Command line

```bash
coldplunge-calc ice 100 65 50 --bag 10 --price 3
coldplunge-calc --metric volume round --height 80 --depth 65 --diameter 80 --body 75
coldplunge-calc chiller 600 8 --state Texas
coldplunge-calc chiller 600 8 --rate 21.5
coldplunge-calc states
```

`--metric` goes before the subcommand and switches to liters, °C, kg and cm.

## Python

```python
from coldplunge_calc import ice_needed, tub_volume, chiller_cost, state_rates

ice_needed(100, 65, 50, bag=10, price_per_bag=3)
# {'ice': 91.0..., 'ice_unit': 'lb', 'bags': 10, 'cost': 30, ...}

tub_volume("rect", 28, 24, length=60, width=26, body_weight=180)
# {'fill': 142.6..., 'fill_depth': 21.1..., 'floor_load': 126.5..., ...}

chiller_cost(600, 8, state="California")["cost_month"]   # 45.03...
```

| Function | Main arguments | Optional |
|---|---|---|
| `ice_needed` | volume, start, target | `ice_temp`, `loss=0.20`, `bag`, `price_per_bag`, `units` |
| `tub_volume` | shape, height, water_depth | `diameter`, `length`, `width`, `body_weight`, `units` |
| `chiller_cost` | watts, hours_per_day | `state`, `cents_per_kwh`, `days_per_month=30.4` |
| `state_rates` | – | – |

`units` is `"us"` (default) or `"metric"`. Impossible input, such as a target warmer than the start, raises `ValueError`.

## Same math elsewhere

The formulas were ported to [JavaScript](https://github.com/divelux/cold-plunge-calc-js), [Go](https://github.com/divelux/coldplunge-calc-go), [Ruby](https://github.com/divelux/cold_plunge_calc), [D](https://github.com/divelux/coldplunge-d) and a few other languages with an AI coding assistant, and every port is checked against this one on thousands of inputs.
