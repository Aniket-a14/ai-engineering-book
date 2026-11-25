buffer = ""
frames = []
for chunk in ["data: hi\n", "\n", "data: bye\n\n"]:
    buffer += chunk
    while "\n\n" in buffer:
        frame, buffer = buffer.split("\n\n", 1)
        frames.append(frame)
print(f"frames={len(frames)}")
print("first=" + frames[0])
print(f"pending={len(buffer)}")
