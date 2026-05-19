g = 9.81
s = 5
force = g * s
data = {
    "marc": {
        "s": 2.13,
        "cal": 1600
    },
    "marti": {
        "s": 2.09,
        "cal": 1350
    },
    "julia": {
        "s": 2.16,
        "cal": 1400
    },
    "pablo": {
        "s": 2.05,
        "cal": 1150
    }
}

for name, info in data.items():
    w = force * info["s"]
    wt = 2 * 10 * w
    rend = wt / (info["cal"] * 4.184)
    print(f"{name}: W = {w:.2f} J, Wt = {wt:.2f}, Rend = {rend:.2f}")
