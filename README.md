# coldplunge-calc

Small, dependency-free Python library and command-line tool for three questions people ask when they set up a cold plunge at home:

1. **How much ice do I need?** An energy balance: the heat taken out of the water equals the heat the ice absorbs while it warms to 0 °C, melts and the meltwater warms to your target.
2. **How much water goes in the tub?** Volume to the brim, how much to pour before you sit down so it reaches your shoulders (your body displaces about 0.9 × its weight in water), the weight of that water and the load on the floor.
3. **What does a chiller cost to run?** watts × hours ÷ 1000 × days × ¢/kWh ÷ 100, with a bundled snapshot of U.S. EIA residential electricity prices for all 50 states and DC.

It is the open logic of the free [cold plunge calculators by DIVELUX Wellness](https://diveluxwellness.com/tools/ice-bath-ice-calculator/); a test compares it with the web versions on 9,000 random inputs.

```bash
conda install -c divelux coldplunge-calc   # or: pip install git+https://github.com/divelux/coldplunge-calc
coldplunge-calc ice 100 65 50 --bag 10 --price 3
coldplunge-calc --metric volume round --height 80 --depth 65 --diameter 80 --body 75
coldplunge-calc chiller 600 8 --state Texas
```

```python
from coldplunge_calc import ice_needed, tub_volume, chiller_cost
ice_needed(100, 65, 50, bag=10)            # gallons, °F -> {'ice': 91.0, 'bags': 10, ...}
tub_volume("rect", 28, 24, length=60, width=26, body_weight=180)
chiller_cost(600, 8, state="California")   # -> cost_month, cost_year, kWh
```

## Constants and assumptions

| value | used for |
|---|---|
| 4.18 kJ/kg·°C | specific heat of water |
| 2.05 kJ/kg·°C | specific heat of ice |
| 333.55 kJ/kg | latent heat of melting ice |
| 25 °F (−3.9 °C) | default temperature of bagged ice |
| 20 % | default allowance for heat gained from the tub, air and your body |
| 231 in³, 8.345 lb | one US gallon of water |

Ice alone can't get water much below about 33 °F (0.5 °C); the result flags that case. Electricity rates: U.S. EIA, Electric Power Monthly, Table 5.6.A, residential average price, September 2026 (preliminary). Rates change every month — use the number from your own bill when you have it (`--rate`).

## Safety

For general education only, not medical advice. Talk to your doctor before cold or heat exposure, especially if you have a heart condition, high blood pressure, are pregnant, or have Raynaud's. Start with short sessions, keep your head above water, don't plunge alone the first times or after alcohol. Run chillers only as the manufacturer's manual says, on a GFCI outlet and without extension cords.

## License

MIT. Made by DIVELUX (Irvine, California) — [diveluxwellness.com](https://diveluxwellness.com/).
