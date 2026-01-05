# ---------- SJF Scheduling ----------

ps = [
    {"at": 0, "bt": 6, "p": 1},  # long job
    {"at": 1, "bt": 2, "p": 2},  # short job
    {"at": 1, "bt": 4, "p": 3},  # medium job
    {"at": 3, "bt": 1, "p": 4}   # very short job arrives later
]

def SJF(ps):
    done, time = [], 0
    while len(done) < len(ps):
        ready = [p for p in ps if 'ct' not in p and p['at'] <= time]
        if ready:
            p = min(ready, key=lambda x: x['bt'])  # pick shortest
            if time < p['at']:
                time = p['at']
            p['ct'] = time + p['bt']
            p['tat'] = p['ct'] - p['at']
            p['wt'] = p['tat'] - p['bt']
            time = p['ct']
            done.append(p)
        else:
            time += 1

    atat = sum(p['tat'] for p in ps) / len(ps)
    awt = sum(p['wt'] for p in ps) / len(ps)

    return ps, atat, awt

print("\n--- SJF Scheduling ---")
result, atat, awt = SJF(ps)
for p in result: print(p)
print("ATAT =", atat, " | AWT =", awt)