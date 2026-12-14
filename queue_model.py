import math

def mmc(lam, mu, c, t):
    # Calculate utilization
    rho = lam / (c * mu)

    # Check if the system is stable
    if rho >= 1:
        return None

    # Calculate offered traffic
    a = lam / mu

    # Calculate P0
    sum_terms = sum(
        (a ** n) / math.factorial(n)
        for n in range(c)
    )

    last_term = (
        (a ** c) /
        (math.factorial(c) * (1 - rho))
    )

    P0 = 1 / (sum_terms + last_term)

    # Calculate probability of waiting
    P_wait = last_term * P0

    # Calculate average queue length
    Lq = P_wait * rho / (1 - rho)

    # Calculate average number in system
    L = Lq + a

    # Calculate waiting and system time in minutes
    Wq = (Lq / lam) * 60
    W = Wq + (60 / mu)

    # Probability that waiting time exceeds t minutes
    P_Wq_gt_t = P_wait * math.exp(
        -(c * mu - lam) * t / 60
    )

    return {
        "rho": rho,
        "P0": P0,
        "P_wait": P_wait,
        "Lq": Lq,
        "L": L,
        "Wq": Wq,
        "W": W,
        "P_Wq_gt_t": P_Wq_gt_t
    }
    
    
def pn(lam, mu, c, n):
    if n < 0 or not isinstance(n, int):
        raise ValueError("n must be a non-negative integer")

    result = mmc(lam, mu, c, 1)

    if result is None:
        return None

    P0 = result["P0"]
    rho = result["rho"]
    a = lam / mu

    if n < c:
        probability = P0 * (a ** n) / math.factorial(n)
    else:
        probability = (
            P0 * (a ** c) / math.factorial(c)
            * (rho ** (n - c))
        )

    return probability

    
def table(lam, mu, c_values, t, cashier_cost, wait_cost):
    results = []

    for c in c_values:
        metrics = mmc(lam, mu, c, t)

        if metrics is None:
            continue

        total_cost = c * cashier_cost + metrics["Lq"] * wait_cost

        row = {
            "c": c,
            "rho": metrics["rho"],
            "P0": metrics["P0"],
            "P_wait": metrics["P_wait"],
            "Lq": metrics["Lq"],
            "L": metrics["L"],
            "Wq": metrics["Wq"],
            "W": metrics["W"],
            "P_Wq_gt_t": metrics["P_Wq_gt_t"],
            "total_cost": total_cost
        }

        results.append(row)

    return results
