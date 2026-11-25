import tiktoken
enc = tiktoken.get_encoding("cl100k_base")
text = "A useful error message names the failed step."
tokens = enc.encode(text)
print("text:", text)
print("token count:", len(tokens))
print("decoded:", enc.decode(tokens))
