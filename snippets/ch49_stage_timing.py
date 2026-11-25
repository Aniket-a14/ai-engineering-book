from time import perf_counter

def measured(label, work):
    start = perf_counter()
    result = work()
    elapsed_ms = (perf_counter() - start) * 1000
    print(f"{label}: {elapsed_ms:.3f} ms")
    return result

# A small local workload to practise stage-level measurement.
answer = measured("sum_stage", lambda: sum(range(100_000)))
print(f"answer: {answer}")
print("scope: local timer demonstration")
