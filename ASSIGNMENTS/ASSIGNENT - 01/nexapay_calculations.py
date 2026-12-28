"""Reproduces Task 5 and Task 6 figures. Run: python nexapay_calculations.py"""
EMAILS, CLICK, SUBMIT, FILTER, MFA = 500, 0.18, 0.30, 0.80, 0.95
CAP, LEGIT, PER_BOT = 10_000, 3_000, 2

def compromised(filter_on=False, mfa_on=False):
    n = EMAILS * ((1 - FILTER) if filter_on else 1) * CLICK * SUBMIT
    return n * ((1 - MFA) if mfa_on else 1)

def min_scrub(bots):
    return max(0, 1 - (CAP - LEGIT) / (bots * PER_BOT))

if __name__ == "__main__":
    for f, m in [(False, False), (True, False), (False, True), (True, True)]:
        print(f"filter={f} mfa={m} compromised={compromised(f, m):.2f}")
    total = LEGIT + 20_000 * PER_BOT
    print(f"total={total} utilisation={total/CAP:.0%} legit_served={CAP*LEGIT/total:.1f}")
    print(f"backlog_fill={1024/40}s half_open_demand={40*60}")
    for b in (20_000, 50_000, 100_000, 150_000, 200_000):
        print(f"{b} min_scrub={min_scrub(b):.2%} load_at_90={LEGIT + b*PER_BOT*0.1:.0f}")
