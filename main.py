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

# from abc import ABC, abstractmethod
#
#
# class Person(ABC):
#     def __init__(self, name, age, birthday, ish_joyi):
#         self.name = name
#         self.age = age
#         self.__birthday = birthday
#         self.__ish_joyi = ish_joyi
#
#     @property
#     def birthday(self):
#         return self.__birthday
#     @birthday.setter
#     def birthday(self, birthday, value):
#         self.__birthday = value
#     @birthday.deleter
#     def birhtday(self):
#         del self.birthday
#
#     @property
#     def ish_joyi(self):
#         return self.__ish_joyi
#     @ish_joyi.setter
#     def ish_joyi(self, value):
#         self.__ish_joyi = value
#     @ish_joyi.deleter
#     def ish_joyi(self):
#         del self.__ish_joyi
#
# class Employee(Person):
#     def __init__(self, name, age, birthday, ish_joyi, manzil):
#         super().__init__(name, age, birthday, ish_joyi)
#         self.__manzil = manzil
#     @property
#     def manzil(self):
#         return self.__manzil
#     @manzil.setter
#     def manzil(self, value):
#         self.__manzil = value
#     @manzil.deleter
#     def manzil(self):
#         del self.manzil
#
# employ = Employee("Aziz", 19, "20 sentabr", "Fergana", "Paletex yonida")
# employ2 = Employee("Adham", 223, "10 oktabr", "Andijon", "Yangi bozor ro'parasida ")
#
# print(getattr(employ, "manzil"))
# setattr(employ, "manzil", "Najot talim ")
# hasattr(employ, "birthday")
# delattr(employ, "ish_joyi")
# print(employ.__dict__)
# -----------------------------------------------------------------


from abc import ABC, abstractmethod


class Course(ABC):
    @abstractmethod
    def info(self):
        pass

    def __init__(self, course_name, duration, students: list, teacher):
        self.__course_name = course_name
        self.__duration = duration
        self.students = students
        self.teacher = teacher

    @property
    def course_name(self):
        return self.__course_name

    @course_name.setter
    def course_name(self, value):
        self.__course_name = value

    @course_name.deleter
    def course_name(self):
        del self.__course_name

    @property
    def duration(self):
        return self.__duration

    @duration.setter
    def duration(self, value):
        self.__duraton = value

    @duration.deleter
    def duration(self):
        del self.__duration


class OnlineCourse(Course):
    def __init__(self, course_name, duration, students, teacher, platform):
        super().__init__(course_name, duration, students, teacher)
        self.__platform = platform

    def info(self):
        return

    @property
    def platform(self):
        return self.__platform

    @platform.setter
    def platform(self, value):
        self.__platform = value

    @platform.deleter
    def platform(self):
        del self.__platform


course = OnlineCourse("Python Backend", 3, ["Ali VAli"], "Aziz", "Udemy")
course2 = OnlineCourse("Web Frontend", 4, ["Sardor", "Jasmin"], "Kamola", "Coursera")

print(getattr(course, "course_name"))
setattr(course, "course_name", "Python Backend 2")
hasattr(course, "course_lastname")
delattr(course, "course_name")

print(getattr(course2, "course_name"))
setattr(course2, "course_name", "Python Backend 2")
hasattr(course2, "course_lastname")
delattr(course2, "course_name")
