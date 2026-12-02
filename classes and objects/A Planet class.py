
class Planet:
    def __init__(self, name, planet_type, star):

        # TypeError validation
        if not all(isinstance(value, str) for value in (name, planet_type, star)):
            raise TypeError('name, planet type, and star must be strings')

        # ValueError validation
        if not name or not planet_type or not star:
            raise ValueError('name, planet_type, and star must be non-empty strings')

        # Instance attributes
        self.name = name
        self.planet_type = planet_type
        self.star = star

    # Orbit method
    def orbit(self):
        return f'{self.name} is orbiting around {self.star}...'

    # String representation method
    def __str__(self):
        return f'Planet: {self.name} | Type: {self.planet_type} | Star: {self.star}'


# Creating three instances
planet_1 = Planet('Earth', 'Terrestrial', 'Sun')
planet_2 = Planet('Jupiter', 'Gas Giant', 'Sun')
planet_3 = Planet('Neptune', 'Ice Giant', 'Sun')


# Printing planet objects
print(planet_1)
print(planet_2)
print(planet_3)

# Calling orbit methods
print(planet_1.orbit())
print(planet_2.orbit())
print(planet_3.orbit())
