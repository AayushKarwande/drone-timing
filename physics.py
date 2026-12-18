# Constants that the drone simulation uses
MASS = .5
G = 9.81
DELTA_T = .001
WEIGHT = MASS * G
MAX_THRUST = 2 * WEIGHT

#=================================================================================================================
def step(height, velocity, thrust):
    """
    Advance the drone 1 ms: take height (m), velocity (m/s) and thrust (N), return the new height and velocity.
    """

    thrust = max(0, min(MAX_THRUST, thrust))
    net_force = thrust - WEIGHT
    acceleration = net_force / MASS

    new_velocity = velocity + (acceleration * DELTA_T)
    new_height = height + (new_velocity * DELTA_T)

    # Ensure the drone does not go below ground level & stops moving downward if it hits the ground
    if new_height < 0:
        new_height = 0
        if new_velocity < 0:
            new_velocity = 0

    return new_height, new_velocity

#=================================================================================================================

# Test block
if __name__ == "__main__":

    # Test A: after 1s ; dropping to 0m
    height = 10
    velocity = 0
    
    for i in range(3000): 
        height, velocity = step(height, velocity, 0)

        if height == 0:
            time = (i + 1) * DELTA_T
            break

    print(f"TEST A: {height}, {time}")

    # Test B: hovering
    height = 1
    velocity = 0

    for i in range(1000):
        height, velocity = step(height, velocity, WEIGHT)

    print(f"TEST B: {height}, {velocity}")

    # Test C: climbing
    height = 0
    velocity = 0
    
    for i in range(1000):
        height, velocity = step(height, velocity, 1.2 * WEIGHT)
    
    print(f"TEST C: {height}, {velocity}")


    