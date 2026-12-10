class WeekDayError(Exception):
    pass


class Weeker:
    __days = ['Pzt', 'Sal', 'Çrş', 'Prş', 'Cum', 'Cts', 'Paz']

    def __init__(self, day):
        try:
            self.__current = Weeker.__days.index(day)
        except ValueError:
            raise WeekDayError

    def __str__(self):
        return Weeker.__days[self.__current]

    def add_days(self, n):
        self.__current = (self.__current + n) % 7

    def subtract_days(self, n):
        self.__current = (self.__current - n) % 7


try:
    weekday = Weeker('Pzt')
    print(weekday)
    weekday.add_days(15)
    print(weekday)
    weekday.subtract_days(23)
    print(weekday)
    weekday = Weeker('Pazartesi')
except WeekDayError:
    print("Üzgünüm sana bu şekilde hizmet edemem.")
