"""First (naive) version, kept to reproduce the failures fixed in risk_calculator.py."""
def calc(value, ef, aro, cost, new_ef, new_aro):
    sle = value * ef
    saving = sle * aro - value * new_ef * new_aro
    return sle, saving, (saving - cost) / cost * 100

print("F1 EF typed as 40:", calc(2_000_000, 40, .25, 60_000, 20, .05))
try:
    print(calc(500_000, 1, .1, 0, 1, .02))
except ZeroDivisionError as e:
    print("F2 cost = 0:", type(e).__name__, e)
tied = {"X": .1 + .2, "Y": .3}
print("F3 tie:", [(i + 1, k, v) for i, (k, v) in enumerate(sorted(tied.items(), key=lambda x: -x[1]))])
