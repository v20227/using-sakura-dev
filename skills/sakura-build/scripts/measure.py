from statistics import median


def summarize(samples):
    return dict(median_ms=median(samples), min_ms=min(samples), max_ms=max(samples))


def compare(rows, names):
    series = {name: [r["ms"] for r in rows if r["case"] == name] for name in names}
    result = {name: summarize(samples) for name, samples in series.items()}
    a, b = [result[name] for name in names]
    change = a["median_ms"] - b["median_ms"]
    spread = max(r["max_ms"] - r["min_ms"] for r in result.values())
    verdict = "within_noise"
    if abs(change) > spread:
        verdict = "faster" if change > 0 else "slower"
    return dict(stats=result, verdict=verdict, delta_ms=change, spread_ms=spread)
