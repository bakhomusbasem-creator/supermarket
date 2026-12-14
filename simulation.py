import random
import heapq

def simulate_mmc(lam, mu, c, n_customers):
    # Check that all inputs are positive
    if lam <= 0 or mu <= 0 or c <= 0 or n_customers <= 0:
        raise ValueError("All inputs must be positive")

    # Calculate utilization
    rho_theoretical = lam / (c * mu)

    # Check system stability
    if rho_theoretical >= 1:
        return None

    # Convert arrival and service rates to customers per minute
    arrival_rate = lam / 60
    service_rate = mu / 60

    # Create a heap containing the availability time of each cashier
    cashiers = [0.0] * c
    heapq.heapify(cashiers)

    current_time = 0.0
    total_waiting_time = 0.0
    total_service_time = 0.0

    # Simulate each customer
    for _ in range(n_customers):

        # Generate the arrival time
        current_time += random.expovariate(arrival_rate)

        # Generate the service time
        service_time = random.expovariate(service_rate)

        # Get the cashier who becomes available first
        available_time = heapq.heappop(cashiers)

        # Calculate when service starts
        start_service = max(current_time, available_time)

        # Calculate waiting time
        waiting_time = start_service - current_time

        # Calculate departure time
        departure_time = start_service + service_time

        # Update cashier availability
        heapq.heappush(cashiers, departure_time)

        total_waiting_time += waiting_time
        total_service_time += service_time

    # Calculate average waiting and total time
    Wq = total_waiting_time / n_customers
    W = (total_waiting_time + total_service_time) / n_customers

    # Estimate cashier utilization over the simulation period
    last_departure = max(cashiers)
    rho = total_service_time / (c * last_departure)

    return {
        "Wq": Wq,
        "W": W,
        "rho": rho
    }
    
