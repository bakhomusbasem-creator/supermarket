import streamlit as st
import matplotlib.pyplot as plt
from queue_model import table
from simulation import simulate_mmc
from inventory_model import eoq, qr_safety, eoq_backorder, cost_curve

st.title("Supermarket Simulation")
tab1, tab2 = st.tabs(["Queue", "Inventory"])

with tab1:
    arrival = st.number_input("Inter-arrival time (min)", min_value=0.01, value=0.5)
    service = st.number_input("Service time (min)", min_value=0.01, value=2.0)
    max_c = st.number_input("Max cashiers c", min_value=1, max_value=100, value=9)
    t = st.number_input("Waiting limit t (min)", min_value=0.0, value=1.0)
    cashier_cost = st.number_input("Cashier cost per hour", min_value=0.0, value=60.0)
    wait_cost = st.number_input("Waiting cost per hour", min_value=0.0, value=100.0)

    lam = 60 / arrival
    mu = 60 / service
    rows = table(lam, mu, range(1, max_c + 1), t, cashier_cost, wait_cost)

    if not rows:
        st.error("System is not stable. Increase c.")
    else:
        best = min(rows, key=lambda r: r["total_cost"])
        st.success(f"Best c = {best['c']}, cost = {best['total_cost']:.1f}")
        st.dataframe(rows)
        st.write("Wq (min)")
        st.line_chart(rows, x="c", y="Wq")
        st.write("Total cost")
        st.line_chart(rows, x="c", y="total_cost")

        if st.button("Run simulation"):
            sim = simulate_mmc(lam, mu, best["c"], 200000)
            st.write("Theory Wq:", round(best["Wq"], 3))
            st.write("Simulation Wq:", round(sim["Wq"], 3))

with tab2:
    D = st.number_input("Annual demand D", min_value=1.0, value=42000.0)
    S = st.number_input("Order cost S", min_value=0.01, value=200.0)
    H = st.number_input("Holding cost H", min_value=0.01, value=3.0)
    p = st.number_input("Shortage cost p", min_value=0.01, value=10.0)
    days = st.number_input("Days per year", min_value=1, value=365)
    lead_days = st.number_input("Lead time (days)", min_value=0.0, value=3.0)
    sigma_daily = st.number_input("Daily demand std", min_value=0.0, value=12.0)
    z = st.number_input("Safety factor z", min_value=0.0, value=1.65)

    Q, N, cycle, rop, tc = eoq(D, S, H, days, lead_days)
    ss, R = qr_safety(D, days, lead_days, sigma_daily, z)
    Qb, i_max, b_max, tcb = eoq_backorder(D, S, H, p)

    st.subheader("EOQ")
    st.write(f"Q = {Q:.2f} | N = {N:.2f} | Cycle = {cycle:.2f} | ROP = {rop:.2f} | TC = {tc:.2f}")
    st.subheader("Safety stock")
    st.write(f"SS = {ss:.2f} | R = {R:.2f}")
    st.subheader("Backorder")
    st.write(f"Q = {Qb:.2f} | Max stock = {i_max:.2f} | Max shortage = {b_max:.2f} | TC = {tcb:.2f}")

    q_values = list(range(int(Q * 0.2) + 1, int(Q * 2) + 2, max(1, int(Q / 50))))
    fig, ax = plt.subplots()
    ax.plot(q_values, cost_curve(D, S, H, q_values))
    ax.scatter([Q], [tc], color="red")
    ax.set_xlabel("Q")
    ax.set_ylabel("Total cost")
    st.pyplot(fig)