# Person nomli ABSTRACT class yozing.
# class ichida 4 ta attributi bo'lsin!
# 2 ta attributi private bo'lsin
# Attributlar uchun propertyda getter, setter, deleter yozing.
#
# Employee classini yozing.
# class Person classidan voris olsin.
# Employee classiga qo'shimcha 1 ta attribut qo'shing.
# Attribut private bo'lsin.
# Attribut uchun propertyda getter, setter, deleter yozing.
#
# Employee classidan 2 ta object oling.
# class objectlarida GRUD ni gettatter, setatter, delatter, hasatter funksiyalari bilan amalga oshiring.

from abc import ABC, abstractmethod

from aiogram.utils.class_attrs_resolver import get_sorted_mro_attrs_resolver


class Person(ABC):
    def __init__(self, name, age, birthday, ish_joyi):
        self.name = name
        self.age = age
        self.__birthday = birthday
        self.__ish_joyi = ish_joyi

    @property
    def birthday(self):
        return self.__birthday
    @birthday.setter
    def birthday(self, birthday, value):
        self.__birthday = value
    @birthday.deleter
    def birhtday(self):
        del self.birthday

    @property
    def ish_joyi(self):
        return self.__ish_joyi
    @ish_joyi.setter
    def ish_joyi(self, value):
        self.__ish_joyi = value
    @ish_joyi.deleter
    def ish_joyi(self):
        del self.__ish_joyi

class Employee(Person):
    def __init__(self, name, age, birthday, ish_joyi, manzil):
        super().__init__(name, age, birthday, ish_joyi)
        self.__manzil = manzil
    @property
    def manzil(self):
        return self.__manzil
    @manzil.setter
    def manzil(self, value):
        self.__manzil = value
    @manzil.deleter
    def manzil(self):
        del self.manzil

employ = Employee("Aziz", 19, "20 sentabr", "Fergana", "Paletex yonida")
employ2 = Employee("Adham", 223, "10 oktabr", "Andijon", "Yangi bozor ro'parasida ")

print(getattr(employ, "manzil"))
setattr(employ, "manzil", "Najot talim ")
hasattr(employ, "birthday")
delattr(employ, "ish_joyi")
print(employ.__dict__)





