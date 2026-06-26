import redis

rd= redis.Redis(decode_responses=True)
print(rd.get("ism"))


