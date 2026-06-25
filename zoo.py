class Animal:
    def __init__(self, name, age):
        self.name = name
        self._age = age

    @property
    def age(self):
        return self._age

    @age.setter
    def age(self, value):
        if value < 0:
            raise ValueError("Возраст не может быть отрицательным")
        if value > 100:
            raise ValueError("Возраст не может быть таким большим")
        self._age = value

    def make_sound(self):
        print(f"{self.name} издает звук")

    def __str__(self):
        return f"Животное: {self.name}\nЛет: {self.age}"


class Lion(Animal):
    def __init__(self, name, age, mane_lenght):
        super().__init__(name, age)
        self.mane_lenght = mane_lenght

    def make_sound(self):
        print("Рррр")

    def __str__(self):
        parent = super().__str__()
        return f"{parent}\nДлина гривы {self.mane_lenght}"


class Elephant(Animal):
    def __init__(self, name, age, trunk_lenght):
        super().__init__(name, age)
        self.trunk_lenght = trunk_lenght

    def make_sound(self):
        print("Тууу")

    def __str__(self):
        parent = super().__str__()
        return f"{parent}\nДлина хобота {self.trunk_lenght}"


class Monkey(Animal):
    def __init__(self, name, age, jump_height):
        super().__init__(name, age)
        self.jump_height = jump_height

    def make_sound(self):
        print("У-У-а-а")

    def __str__(self):
        parent = super().__str__()
        return f"{parent}\nВысота прыжка {self.jump_height}"


class ZooKeeper:
    def __init__(self, name):
        self.name = name

    def feed_animal(self, animal):
        print(f"{self.name} кормит {animal.name}")
        animal.make_sound()


class Zoo:
    def __init__(self, name):
        self.name = name
        self.animals = []
        self.keeper = None

    def add_animal(self, animal):
        for existing in self.animals:
            if existing.name == animal.name:
                print(f"Животное {animal.name} уже есть в зоопарке")
                return
        self.animals.append(animal)
        print(f"Животное {animal.name} добавлено")

    def show_all(self):
        if len(self.animals) != 0:
            print()
            print("Все животные в зоопарке:\n")
            for animal in self.animals:
                print(animal)
            print()
        else:
            print("В зоопарке нет животных")

    def __len__(self):
        return len(self.animals)

    def __getitem__(self, index):
        return self.animals[index]


zoo = Zoo("Московский зоопарк")
keeper = ZooKeeper("Иван")
zoo.keeper = keeper

lion = Lion("Симба", 5, 30)
elephant = Elephant("Дамбо", 10, 2.5)
monkey = Monkey("Чичи", 3, 5)

zoo.add_animal(lion)
zoo.add_animal(elephant)
zoo.add_animal(monkey)

zoo.show_all()

keeper.feed_animal(lion)
keeper.feed_animal(elephant)

print(f"Всего животных: {len(zoo)}")
print(zoo[0])
