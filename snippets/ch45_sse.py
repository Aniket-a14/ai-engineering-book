import json

# Parse one complete Server-Sent Event frame. A production parser must also buffer partial frames.
frame = 'event: token\ndata: {"text":"hello"}\n\n'
fields = dict(line.split(": ", 1) for line in frame.strip().splitlines())
event = json.loads(fields["data"])
print(f"event={fields['event']} text={event['text']}")
print(f"frame_complete={frame.endswith(chr(10) * 2)}")
print("transport=server-to-client")
