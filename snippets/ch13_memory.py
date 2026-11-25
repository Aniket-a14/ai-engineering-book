params, bytes_weight = 1_700_000_000, 0.6
layers, heads, dim, bytes_kv, tokens = 28, 4, 128, 2, 4096
weights = params * bytes_weight
kv = 2 * layers * heads * dim * bytes_kv * tokens
reserve = 0.8e9
print(f"weights: {weights/1e9:.2f} GB; KV: {kv/1e9:.2f} GB")
print(f"reserve: {reserve/1e9:.2f} GB; estimate: {(weights+kv+reserve)/1e9:.2f} GB")
print("Illustrative; compare with runtime memory.")
