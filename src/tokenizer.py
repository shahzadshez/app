import tiktoken
enc = tiktoken.encoding_for_model('gpt-4o')

text = "Hello, shahzad" 

token = enc.encode(text)
print(token)


dec = enc.decode(token)
print(dec)