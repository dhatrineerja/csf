# ---------- Priority Scheduling ----------

ps = [
    {"at": 0, "bt": 5, "p": 2},  # medium priority
    {"at": 1, "bt": 3, "p": 1},  # highest priority (smaller p = higher)
    {"at": 2, "bt": 8, "p": 4},  # lowest priority
    {"at": 3, "bt": 6, "p": 3}   # medium priority
]

def Priority(ps):
    done, time = [], 0
    while len(done) < len(ps):
        ready = [p for p in ps if 'ct' not in p and p['at'] <= time]
        if ready:
            p = min(ready, key=lambda x: x['p'])  # pick highest priority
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

print("\n--- Priority Scheduling ---")
result, atat, awt = Priority(ps)
for p in result: print(p)
print("ATAT =", atat, " | AWT =", awt)