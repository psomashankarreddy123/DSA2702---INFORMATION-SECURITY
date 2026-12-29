"""NexaPay risk calculator. Run: python risk_calculator.py
EF values are fractions from 0 to 1 (40% = 0.40)."""

def calc(name, value, ef, aro, cost, new_ef, new_aro):
    if not (0 <= ef <= 1 and 0 <= new_ef <= 1):
        raise ValueError("EF must be a fraction from 0 to 1")
    if value < 0 or aro < 0 or new_aro < 0 or cost < 0:
        raise ValueError("Value, ARO and cost cannot be negative")
    sle, new_sle = value * ef, value * new_ef
    ale, new_ale = sle * aro, new_sle * new_aro
    saving = ale - new_ale
    net = saving - cost
    rosi = round(net / cost * 100, 6) if cost else None
    return dict(name=name, sle=sle, ale=ale, new_ale=new_ale, saving=saving, net=net, rosi=rosi)

def rank(results):
    """Highest ROSI first; equal ROSI share a rank; undefined ROSI goes last."""
    key = lambda r: float("-inf") if r["rosi"] is None else r["rosi"]
    ordered = sorted(results, key=lambda r: (-key(r), -r["net"], r["name"]))
    return [(1 + sum(key(o) > key(r) for o in ordered), r) for r in ordered]

def show(title, cases):
    print(title)
    for n, r in rank([calc(*c) for c in cases]):
        rosi = "n/a" if r["rosi"] is None else f"{r['rosi']:.2f}%"
        print(f"  rank {n} {r['name']}: SLE {r['sle']:,.0f} ALE {r['ale']:,.0f} -> {r['new_ale']:,.0f} "
              f"saving {r['saving']:,.0f} net {r['net']:,.0f} ROSI {rosi}")

BASE = [("DB", 2_000_000, .40, .25, 60_000, .20, .05),
        ("Gateway", 500_000, 1.0, .10, 30_000, 1.0, .02),
        ("Laptops", 150_000, .50, 2.0, 25_000, .50, .5)]

if __name__ == "__main__":
    show("T1 baseline", BASE)
    show("T2 ARO = 0", [("Zero", 500_000, 1, 0, 30_000, 1, 0)])
    show("T3 EF = 100%", [("FullLoss", 500_000, 1.0, .1, 30_000, 1.0, .02)])
    show("T4 cost above saving", [("Costly", 500_000, 1, .05, 30_000, 1, .01)])
    show("T5 tied ROSI", [("X", 100_000, 1, .4, 10_000, 1, .1), ("Y", 200_000, 1, .4, 20_000, 1, .1)])
    try:
        calc("bad", 2_000_000, 40, .25, 60_000, 20, .05)
    except ValueError as e:
        print("T6 EF = 40 rejected:", e)
    show("T7 cost = 0", [("Free", 500_000, 1, .1, 0, 1, .02)])
    show("Task 11 gateway ARO 0.2", [("Gateway", 500_000, 1, .2, 30_000, 1, .02)])
