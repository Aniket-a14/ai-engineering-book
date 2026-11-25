# A tiny PPM image is easy to inspect without an image library or a model.
image = b"P3\n2 1\n255\n255 0 0 0 0 255\n"
magic, width_token, height_token, maximum, *pixels = image.split()
width, height = int(width_token), int(height_token)
print(f"format={magic.decode()} size={width}x{height} pixels={width * height}")
print(f"max_channel={maximum.decode()}")
print(f"first_rgb={' '.join(value.decode() for value in pixels[:3])}")
