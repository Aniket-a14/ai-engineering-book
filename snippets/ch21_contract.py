def assemble(requirements):
    if not requirements:
        raise ValueError("no validated requirements")
    ids = [item["id"] for item in requirements]
    if len(ids) != len(set(ids)):
        raise ValueError("duplicate requirement id")
    return "\\n".join(f"{item['id']}: {item['text']}" for item in requirements)
print(assemble([{"id": "R1", "text": "Export reports as CSV"}]))
try:
    assemble([])
except ValueError as error:
    print(f"blocked: {error}")
