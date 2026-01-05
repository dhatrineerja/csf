 #---------- FCFS Scheduling ----------

ps = [
    {"at": 0, "bt": 4, "p": 1},  # arrives first
    {"at": 1, "bt": 3, "p": 2},  # arrives second
    {"at": 2, "bt": 1, "p": 3},  # arrives later
    {"at": 3, "bt": 2, "p": 4}   # arrives last
]

def FCFS(ps):
    ps = sorted(ps, key=lambda x: x['at'])  # sort by arrival
    time = 0
    for p in ps:
        if time < p['at']:
            time = p['at']
        p['ct'] = time + p['bt']
        p['tat'] = p['ct'] - p['at']
        p['wt'] = p['tat'] - p['bt']
        time = p['ct']

    atat = sum(p['tat'] for p in ps) / len(ps)
    awt = sum(p['wt'] for p in ps) / len(ps)

    return ps, atat, awt

print("\n--- FCFS Scheduling ---")
result, atat, awt = FCFS(ps)
for p in result: print(p)
print("ATAT =", atat, " | AWT =", awt)