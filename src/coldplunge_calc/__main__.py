"""Command line: coldplunge-calc ice|volume|chiller ..."""
import argparse
import sys

from . import chiller_cost, ice_needed, state_rates, tub_volume, __version__

NOTE = ("For general education only, not medical advice. Talk to your doctor before cold or heat exposure, "
        "especially if you have a heart condition, high blood pressure, are pregnant, or have Raynaud's.")


def main(argv=None):
    p = argparse.ArgumentParser(prog="coldplunge-calc", description="Cold plunge math: ice, tub volume, chiller cost.",
                                epilog="Web versions: https://diveluxwellness.com/tools/")
    p.add_argument("--version", action="version", version=__version__)
    p.add_argument("--metric", action="store_true", help="liters, °C, kg, cm instead of gallons, °F, lb, in")
    s = p.add_subparsers(dest="cmd", required=True)
    a = s.add_parser("ice", help="how much ice to cool the water")
    a.add_argument("volume", type=float); a.add_argument("start", type=float); a.add_argument("target", type=float)
    a.add_argument("--loss", type=float, default=20, help="heat loss allowance, percent (default 20)")
    a.add_argument("--bag", type=float, help="bag size (lb or kg)"); a.add_argument("--price", type=float, help="price per bag")
    b = s.add_parser("volume", help="tub volume and fill line")
    b.add_argument("shape", choices=["round", "rect", "oval"]); b.add_argument("--height", type=float, required=True)
    b.add_argument("--depth", type=float, required=True, help="water depth you want while sitting in it")
    b.add_argument("--diameter", type=float); b.add_argument("--length", type=float); b.add_argument("--width", type=float)
    b.add_argument("--body", type=float, default=0.0, help="body weight (lb or kg)")
    c = s.add_parser("chiller", help="monthly electricity cost of a chiller")
    c.add_argument("watts", type=float); c.add_argument("hours", type=float)
    c.add_argument("--state"); c.add_argument("--rate", type=float, help="your rate, cents per kWh")
    s.add_parser("states", help="list bundled EIA state rates")
    x = p.parse_args(argv)
    u = "metric" if x.metric else "us"
    try:
        if x.cmd == "ice":
            r = ice_needed(x.volume, x.start, x.target, loss=x.loss / 100, bag=x.bag, price_per_bag=x.price, units=u)
            print(f"Ice: {r['ice']:.0f} {r['ice_unit']}" + (f" ({r['bags']} bags)" if r["bags"] else "")
                  + (f", ${r['cost']:.2f}" if r["cost"] is not None else ""))
            print(f"Heat to remove: {r['heat_btu']:.0f} BTU; water rises by {r['water_rise']:.1f} {r['water_rise_unit']}")
            if r["below_ice_limit"]:
                print("Ice alone can't bring water below about 33°F (0.5°C). Use a chiller for colder water.")
        elif x.cmd == "volume":
            r = tub_volume(x.shape, x.height, x.depth, diameter=x.diameter, length=x.length, width=x.width,
                           body_weight=x.body, units=u)
            print(f"Fill with {r['fill']:.0f} {r['volume_unit']} (to {r['fill_depth']:.1f} {r['length_unit']}); "
                  f"brim {r['brim']:.0f} {r['volume_unit']}")
            print(f"Water weight {r['water_weight']:.0f} {r['weight_unit']}; floor load {r['floor_load']:.0f} {r['load_unit']}")
        elif x.cmd == "chiller":
            r = chiller_cost(x.watts, x.hours, state=x.state, cents_per_kwh=x.rate)
            print(f"{r['kwh_day']:.2f} kWh/day, {r['kwh_month']:.0f} kWh/month at {r['cents_per_kwh']:.2f}¢/kWh")
            print(f"${r['cost_month']:.2f} per month, ${r['cost_year']:.2f} per year")
        else:
            d = state_rates()
            for k, v in d["states"].items():
                print(f"{k:22s} {v:6.2f}")
            print(f"{'U.S. average':22s} {d['us_average']:6.2f}   ({d['source']})")
    except (ValueError, KeyError) as e:
        print("error:", e, file=sys.stderr)
        return 2
    print(NOTE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
