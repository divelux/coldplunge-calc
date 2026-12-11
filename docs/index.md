# coldplunge-calc

A home cold plunge raises three plain questions, and all three can be worked out on paper:

1. [How much ice cools my tub?](ice.md)
2. [How much water do I pour so it doesn't spill when I sit down?](tub.md)
3. [What will a chiller add to the electric bill?](chiller.md)

These pages show the formulas, the assumptions behind them and how far off the answers can be. The same math is in the small [Python library and command-line tool](usage.md) that this documentation belongs to. It has no dependencies and an MIT license.

```bash
conda install -c divelux coldplunge-calc
coldplunge-calc ice 100 65 50 --bag 10 --price 3
```

DIVELUX, a store for home cold and heat gear in Irvine, California, wrote the library for its own web calculators. No code? Use [the calculators in a browser](https://diveluxwellness.com/tools/).

## Safety first

For general education only, not medical advice. Talk to your doctor before cold or heat exposure, especially if you have a heart condition, high blood pressure, are pregnant, or have Raynaud's.

Start with short sessions. Keep your head above water. Don't plunge alone the first times, and never after alcohol. Run a chiller only as its maker says, on a GFCI outlet, without extension cords.
