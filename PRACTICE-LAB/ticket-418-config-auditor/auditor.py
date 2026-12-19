import json

ALLOWED_DRIFT = {"replicas", "log_level", "db_host"}


def is_empty(val):
    return val is None or (isinstance(val, str) and val.strip() == "")


def same_value(a, b):
    if isinstance(a, bool) != isinstance(b, bool):
        return False
    return a == b


with open("staging_config.json", encoding="utf-8") as f:
    staging = json.load(f)

with open("production_config.json", encoding="utf-8") as f:
    prod = json.load(f)

s_keys, p_keys = set(staging), set(prod)

print("Missing in prod:", sorted(s_keys - p_keys))
print("Extra in prod:", sorted(p_keys - s_keys))

print("Drifted in prod:")
for k in sorted(s_keys & p_keys):
    if k not in ALLOWED_DRIFT and not same_value(staging[k], prod[k]):
        print(f"  {k}: {staging[k]!r} -> {prod[k]!r}")

empty = [
    k for k in sorted(s_keys & p_keys)
    if not is_empty(staging[k]) and is_empty(prod[k])
]
print("Empty in prod:", empty)