# Body.py - a physical body that can receive or give heat

class Body:
    def __init__(self, mass, heat_capacity, temperature):
        if mass > 0:
            self.mass = mass
        else:
            print('Error: mass must be greater than 0. Using 1 kg instead.')
            self.mass = 1

        if heat_capacity > 0:
            self.heat_capacity = heat_capacity
        else:
            print('Error: heat capacity must be greater than 0. Using 1 J/kg°C instead.')
            self.heat_capacity = 1

        if temperature >= 0:
            self.temperature = temperature
        else:
            print('Error: temperature must be 0 or above. Using 0 °C instead.')
            self.temperature = 0

    def heat_add(self, heat):
        delta_t = heat / (self.mass * self.heat_capacity)
        self.temperature += delta_t
        return self.temperature


if __name__ == '__main__':
    body = Body(100, 0.15, 200)
    print(body.heat_add(20))
    print(body.heat_add(-40))