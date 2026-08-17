import hashlib

answer = 1
text = "yzbqklnj"
both = text + str(answer)
result = hashlib.md5(both.encode()).hexdigest()

while result[:5] != '00000':
  answer += 1
  both = text + str(answer)
  result = hashlib.md5(both.encode()).hexdigest()
print(answer)

# SOLUTION CLAUDE

# import hashlib

# secret_key = "yzbqklnj"
# answer = 0

# while True:
#     hash_result = hashlib.md5((secret_key + str(answer)).encode()).hexdigest()
#     if hash_result[:5] == '00000':
#         break
#     answer += 1

# print(answer)