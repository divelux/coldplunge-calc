# How much ice

## The balance

Warm water gives up heat; ice takes it in three steps: it warms to 0 °C, melts, and then the meltwater warms to your target.

```
heat from water = m_water × 4.18 × (T_start − T_target) × (1 + loss)
heat per kg ice = 2.05 × (0 − T_ice) + 333.55 + 4.18 × T_target
ice             = heat from water ÷ heat per kg ice
```

Temperatures are in °C and masses in kg. Almost all of the cooling comes from melting: 333.55 of roughly 380 kJ per kilogram in a typical bath. That's why ice that hasn't melted yet hasn't done its job, and why stirring helps.

## Pounds of ice, ready to read

Ice at 25 °F, 20 % allowance for the tub, the air and your body:

| Tub | 75 → 55 °F | 70 → 55 °F | 65 → 50 °F | 60 → 50 °F | 70 → 45 °F |
|---|---|---|---|---|---|
| 60 gal | 71 | 53 | 55 | 36 | 94 |
| 80 gal | 94 | 71 | 73 | 49 | 125 |
| 100 gal | 118 | 88 | 91 | 61 | 156 |
| 120 gal | 141 | 106 | 109 | 73 | 188 |
| 150 gal | 177 | 132 | 137 | 91 | 235 |

Melted ice also adds water. Ninety pounds makes about 11 gallons, so leave room for it.

## What changes the answer

For 100 gallons from 65 to 50 °F:

| Assumption | Ice, lb | Difference |
|---|---|---|
| 20 % allowance, ice at 25 °F (default) | 91 | – |
| no allowance | 76 | −17 % |
| 40 % allowance | 106 | +17 % |
| ice at 32 °F, already wet | 93 | +2 % |
| ice at 0 °F, from a deep freezer | 85 | −7 % |

The allowance for heat leaking in matters far more than how cold the ice is. An uninsulated tub in the sun needs a bigger one. The starting temperature matters most of all, so measure the tap water instead of guessing.

## The limit

Ice and water together settle at 32 °F. In a real tub you won't get much below about 33 °F, however much you add; the library sets `below_ice_limit` when a target is past that point. That's no goal either: for a beginner it is far too cold.
