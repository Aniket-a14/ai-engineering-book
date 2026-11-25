def percentile(values, p):
    values = sorted(values)
    return values[round((len(values) - 1) * p)]
samples = [80, 82, 84, 90, 400]
print("p50_ms:", percentile(samples, .50))
print("p95_ms:", percentile(samples, .95))
