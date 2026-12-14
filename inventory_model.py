import math
import matplotlib.pyplot as plt 

D = 42000  
S = 200  
H = 3  
days = 365  
lead_days = 3  
sigma_daily = 12  
z = 1.65  
p = 10  


def eoq(D, S, H, days, lead_days):
    Q = math.sqrt((2 * D * S) / H)
    N = D / Q
    Cycle = days / N
    ROP = (D / days) * lead_days
    TC = ((D / Q) * S) + ((Q / 2) * H)
    return Q, N, Cycle, ROP, TC


def qr_safety(D, days, lead_days, sigma_daily, z):
    d = D / days
    ss = z * sigma_daily * math.sqrt(lead_days)
    R = (d * lead_days) + ss
    return ss, R 


def eoq_backorder(D, S, H, p):
    Q = math.sqrt(((2 * D * S) / H) * ((H + p) / p))
    I_max = Q * (p / (H + p))
    B_max = Q * (H / (H + p))
    TC = ((D * S) / Q) + ((H * (I_max ** 2)) / (2 * Q)) + ((p * (B_max ** 2)) / (2 * Q))
    return Q, I_max, B_max, TC


def cost_curve(D, S, H, q_values):  
    if isinstance(q_values, (int, float)):  
        return ((D * S) / q_values) + ((H * q_values) / 2)  
    return [((D * S) / q) + ((H * q) / 2) for q in q_values] 


if __name__ == "__main__":  
    Q, N, Cycle, ROP, TC = eoq(D, S, H, days, lead_days)
    print("EOQ Results:")
    print(f"Q = {Q}\nN = {N}\nCycle = {Cycle}\nROP = {ROP}\nTC = {TC}")

    print("\nSafety Stock Results:")
    ss, R = qr_safety(D, days, lead_days, sigma_daily, z)  
    print(f"ss = {ss}\nR = {R}")  

    print("\nBackorder Results:")
    Q_b, I_max, B_max, TC_b = eoq_backorder(D, S, H, p)
    print(f"Q = {Q_b}\nI_max = {I_max}\nB_max = {B_max}\nTC = {TC_b}")

    print("\nCost Curve Results:")
    q_values = list(range(500, 5001, 250)) 
    tc_values = cost_curve(D, S, H, q_values)  
    for q_val, tc_val in zip(q_values, tc_values):  
        print(f"Q = {q_val} -> TC = {tc_val:.2f}")  

    plt.figure(figsize=(8, 5))  
    plt.plot(q_values, tc_values, marker="o", label="Total Cost Curve")  
    plt.scatter([Q], [TC], color="red", zorder=5, label=f"Q* = {Q:.2f}, Min TC = {TC:.2f}")  
    plt.axvline(Q, color="red", linestyle="--", alpha=0.6)  
    plt.title("EOQ Cost Curve")  
    plt.xlabel("Order Quantity (Q)")  
    plt.ylabel("Total Cost (TC)")  
    plt.legend()  
    plt.grid(True, alpha=0.3) 
    plt.tight_layout()  
    plt.show()  
