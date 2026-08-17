import hashlib

secret_key = "yzbqklnj"
answer = 1

while True:
  hash_result = hashlib.md5((secret_key + str(answer)).encode()).hexdigest()
  if hash_result[:6] == '000000':
    break
  answer += 1
print(answer)