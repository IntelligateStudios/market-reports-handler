import json, os
RUN = "/home/user/Games-AI-art/runs/2026-11-26-1602-igt-mystery-of-the-lamp-secret-bazaar"
F = "title role subject style rendering colour lighting ambience materials variants motion construction notes".split()
def u(*a):
    assert len(a) == len(F), len(a)
    return dict(zip(F, a))
def save(name, d):
    os.makedirs(RUN + "/analysis", exist_ok=True)
    json.dump(d, open(f"{RUN}/analysis/{name}.json", "w"), indent=1, ensure_ascii=False)
    print(name, len(d))
