def max_distance(fuel_capacity, fuel_efficiency, tire_weight):
    max_dist = 0
    # Dynamic programming table
    dp = [0] * (fuel_capacity + 1)
    for fuel_used in range(1, fuel_capacity + 1):
        # Distance using fuel
        distance = fuel_used * fuel_efficiency
        # Check if spare tire reduces usable fuel
        if fuel_used >= tire_weight:
            effective_fuel = fuel_used - tire_weight
            distance = effective_fuel * fuel_efficiency
        # Update DP
        dp[fuel_used] = max(dp[fuel_used - 1], distance)
    return dp[fuel_capacity]

# Example usage
fuel_capacity = 10      # Maximum fuel capacity
fuel_efficiency = 20    # Miles per gallon
tire_weight = 2         # Weight of spare tire
max_dist = max_distance(fuel_capacity, fuel_efficiency, tire_weight)
print("Maximum distance the spare tire can travel:", max_dist, "miles")