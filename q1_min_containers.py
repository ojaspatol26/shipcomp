def min_containers(shipments, container_limits):
    total_units = sum(shipments)
    container_limits.sort(reverse=True)
    used = 0
    for c in container_limits:
        if total_units <= 0:
            break
        total_units -= c
        used += 1
    return used if total_units <= 0 else -1

if __name__ == "__main__":
    print(min_containers([10,20,30],[15,15,20,10]))  # 4
