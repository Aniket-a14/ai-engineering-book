def verify(result, required):
    return all(field in result and result[field] for field in required)

complete = verify({"claim": "Refunds take five days", "source": "p2"}, ["claim", "source"])
incomplete = verify({"claim": "", "source": "p2"}, ["claim", "source"])
assert complete and not incomplete
print("complete result:", complete)
print("empty claim:", incomplete)
print("required fields:", "claim,source")
