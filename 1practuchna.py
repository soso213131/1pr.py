class Ludstvo:
    def __init__(self, imya, vik):
        self.imya = imya        # публічний атрибут
        self._vik = vik         # захищений атрибут (інкапсуляція)

    def informaciya(self):
        return f"Ім'я: {self.imya}, Вік: {self._vik}"

    def diyalnist(self):
        return "Людина живе у суспільстві"


class Student(Ludstvo):
    def __init__(self, imya, vik, navchalniy_zaklad):
        super().__init__(imya, vik)
        self.__navchalniy_zaklad = navchalniy_zaklad  # приватний атрибут
w
    # Поліморфізм (перевизначення методу)
    def diyalnist(self):
        return "Студент навчається в університеті"

    def get_zaklad(self):
        return self.__navchalniy_zaklad


# Перевірка роботи програми
osoba = Ludstvo("Олег", 40)
student = Student("Андрій", 19, "КПІ")

print(osoba.informaciya())
print(osoba.diyalnist())

print(student.informaciya())
print(student.diyalnist())
print("Навчальний заклад:", student.get_zaklad())
