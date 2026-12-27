"""Homelab Room Paint Calculator - litres, primer and cost for a room."""
import math
from dataclasses import dataclass

@dataclass
class Room:
    length_m: float; width_m: float; height_m: float
    doors: int = 1; windows: int = 2; paint_ceiling: bool = True

def paintable_area(r: Room):
    walls = 2*(r.length_m+r.width_m)*r.height_m
    ceiling = r.length_m*r.width_m if r.paint_ceiling else 0
    openings = r.doors*1.9 + r.windows*1.5  # sq m per door/window
    return walls, ceiling, openings, walls+ceiling-openings

def estimate(r, coats=2, coverage=10.0, wastage=0.10, price_per_litre=450, primer_price=220):
    walls, ceiling, openings, net = paintable_area(r)
    litres = net*coats/coverage*(1+wastage)
    primer_litres = net/12.0*(1+wastage)  # one primer coat
    cans = math.ceil(litres/4)  # 4L cans
    return dict(walls=walls,ceiling=ceiling,openings=openings,net=net,
                litres=litres,primer=primer_litres,cans=cans,
                paint_cost=cans*4*price_per_litre,
                primer_cost=math.ceil(primer_litres)*primer_price)

def main():
    room = Room(4.5, 3.6, 3.0, doors=1, windows=2)
    e = estimate(room)
    print("=== Room Paint Calculator ===")
    print(f"Room {room.length_m}m x {room.width_m}m x {room.height_m}m")
    print(f"Wall area    : {e['walls']:.1f} sq m")
    print(f"Ceiling area : {e['ceiling']:.1f} sq m")
    print(f"Doors/windows: -{e['openings']:.1f} sq m")
    print(f"Net paintable: {e['net']:.1f} sq m")
    print(f"\nPaint needed (2 coats): {e['litres']:.1f} L  -> buy {e['cans']} x 4L cans")
    print(f"Primer needed (1 coat): {e['primer']:.1f} L")
    print(f"Paint cost : Rs {e['paint_cost']:,}")
    print(f"Primer cost: Rs {e['primer_cost']:,}")
    print(f"TOTAL      : Rs {e['paint_cost']+e['primer_cost']:,}")
    for name,price in [("Economy",280),("Premium",450),("Luxury",750)]:
        print(f"  {name:<8} tier total: Rs {estimate(room,price_per_litre=price)['paint_cost']+e['primer_cost']:,}")

if __name__ == "__main__":
    main()
