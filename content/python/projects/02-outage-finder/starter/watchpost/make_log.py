"""Makes a realistic log to work on. Finished code: read, do not edit."""
import random
from datetime import datetime, timedelta


def make_log(path, checks=12_500):
    """Write one check a minute for four services: 50,000 lines, some damaged.

    The random numbers start from a fixed seed, so the log is always the same.
    """
    rng = random.Random(7)
    fails = {"shop": 0.0004, "blog": 0.002, "mail": 0.001, "backup": 0.004}
    down_for = dict.fromkeys(fails, 0)  # minutes each service stays down
    start = datetime(2026, 12, 1)
    with open(path, "w") as f:
        for minute in range(checks):
            when = (start + timedelta(minutes=minute)).isoformat()
            for name, chance in fails.items():
                if down_for[name] == 0 and rng.random() < chance:
                    down_for[name] = rng.randint(1, 90)
                if name == "backup" and minute == checks - 25:
                    down_for[name] = 1000  # still down when the log ends
                if down_for[name]:
                    down_for[name] -= 1
                    line = f"{when} [{name}] down -"
                else:
                    line = f"{when} [{name}] up {rng.randint(5, 250)}ms"
                if rng.random() < 0.0002:
                    line = line[: rng.randint(5, 30)]  # a write cut short
                f.write(line + "\n")
