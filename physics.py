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
    new_height = height + (velocity * DELTA_T)

    return new_height, new_velocity

#=================================================================================================================

# Test block
if __name__ == "__main__":

    print(WEIGHT, MAX_THRUST, step(1.0, 0.0, WEIGHT))
    