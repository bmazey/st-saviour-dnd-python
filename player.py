# step 1: define your class
class Player:
    # step 2: define data members and types
    # step 3: define our __init__()
    def __init__(self, name: str, role: str):
        self.name = name
        self.role = role
        self.health = 100
        self.armor = 10.0
        self.is_alive = True

    # step 4: definig our supporting functions
    def take_damage(self, damage: int):
        self.health -= damage
        if self.health <= 0:
            self.is_alive = False
            print(f'{self.name} the {self.role} took fatal damage!')
        else:
            print(f'{self.name} the {self.role} took {damage} damage!')
