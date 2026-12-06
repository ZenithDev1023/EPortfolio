# Section 4 - Worm Propagation Simulation

import random

hosts = {}
infected_hosts = []
attempts = 2

for i in range(100):
    hosts[f"host{i}"] = {"infected": False, "connections": []}


def infect_host(host_id: str) -> bool:
    if not hosts[host_id]["infected"]:
        hosts[host_id]["infected"] = True
        infected_hosts.append(host_id)
        print(f"{host_id} is not infected. Infecting now")
        return True
    return False


def simulate_worm_propagation() -> None:
    for i in range(100):
        host_id = f"host{i}"
        hosts[host_id]["connections"] = [
            {"host_id": f"host{j}"} for j in range(100) if i != j
        ]
        
    infect_host(f"host{random.randrange(100)}")
    tick = 0

    while True:
        spreaders = [h for h in hosts if hosts[h]["infected"]]
        new_infections = 0

        for spreader in spreaders:
            connected_hosts = hosts[spreader]["connections"]
            for _ in range(attempts):
                target = random.choice(connected_hosts)["host_id"]
                if infect_host(target):
                    new_infections += 1

        total_infected = len(infected_hosts)
        print(f"Tick {tick}: {total_infected} infected (+{new_infections})")
        tick += 1

        if new_infections == 0 or total_infected == len(hosts):
            break
      

simulate_worm_propagation()