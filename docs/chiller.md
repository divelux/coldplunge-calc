# Chiller running cost

```
kWh per month = watts × hours per day ÷ 1000 × 30.4
cost          = kWh × price per kWh
```

`watts` is what the chiller draws while the compressor runs (on the nameplate, or from a plug-in meter). `hours` is how long the compressor actually runs in a day, not how long the unit is plugged in. That second number is the one people get wrong.

## A 600 W chiller running 8 hours a day

| State | ¢/kWh | Per month | Per year |
|---|---|---|---|
| Florida | 14.74 | $21.51 | $258 |
| Washington | 15.00 | $21.89 | $263 |
| Texas | 15.91 | $23.22 | $279 |
| New York | 28.42 | $41.47 | $498 |
| California | 30.86 | $45.03 | $541 |
| Hawaii | 48.31 | $70.49 | $846 |

Prices are residential averages from the U.S. Energy Information Administration, [Electric Power Monthly, Table 5.6.A](https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=epmt_5_6_a), September 2026, preliminary. `coldplunge-calc states` lists all of them. The price on your own bill beats a state average: pass it with `--rate`.

## How to find your hours

Plug the chiller into a watt meter for a week and read the kWh; then no guess is needed. Without a meter, count how often it cycles on a normal day. Run time goes up with warm air around the tub, no cover, a lower set point and a larger water volume. Nights are often cheaper on time-of-use plans, so cooling before the morning can cost less.
