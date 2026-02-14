users = [
    {"name": "ali", "role": "admin"},
    {"name": "fatemeh", "role": "user"},
    {"name": "sara", "role": "admin"}
]
all_roles = [user['role'] for user in users]
unique_roles = set(all_roles)
print(unique_roles)
import collections
all_roles = [user['role'] for user in users]
role_counts = collections.Counter(all_roles)
for user in users:
    match user['role']:
        case "admin":
            print(f"{user['name']}: دسترسی کامل.")
        case "user":
            print(f"{user['name']}: دسترسی محدود.")
        case _:
            print(f"{user['name']}: نقش نامشخص.")