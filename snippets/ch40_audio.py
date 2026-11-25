import io
import wave

# The PCM payload is synthetic silence; this checks WAV metadata, not speech recognition.
buffer = io.BytesIO()
with wave.open(buffer, "wb") as wav:
    wav.setnchannels(1)
    wav.setsampwidth(2)
    wav.setframerate(16_000)
    wav.writeframes(b"\0\0" * 16_000)
with wave.open(io.BytesIO(buffer.getvalue()), "rb") as wav:
    seconds = wav.getnframes() / wav.getframerate()
    print(f"channels={wav.getnchannels()} rate={wav.getframerate()}Hz duration={seconds:.1f}s")
    print(f"frames={wav.getnframes()} sample_width={wav.getsampwidth()} bytes")
    print(f"compression={wav.getcomptype()}")
