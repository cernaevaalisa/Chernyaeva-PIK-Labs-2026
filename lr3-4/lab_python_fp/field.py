def field(items, *args):
    assert len(args) > 0

    if len(args) == 1:
        key = args[0]
        for item in items:
            value = item.get(key)
            if value is not None:
                yield value
    else:
        keys = args
        for item in items:
            result = {}
            for k in keys:
                if item.get(k) is not None:
                    result[k] = item.get(k)
            if result:
                yield result

# Тема задачи 1: иерархия классов
class Aircraft:
    def __init__(self, name, speed_kmh, fuel_per_km):
        self.name = name
        self.speed_kmh = speed_kmh
        self.fuel_per_km = fuel_per_km

    def fuel_consumption(self, distance_km):
        return self.fuel_per_km * distance_km

    def travel_time(self, distance_km):
        if self.speed_kmh <= 0:
            raise ValueError("Скорость должна быть положительной")
        return distance_km / self.speed_kmh

    def print_characteristics(self):
        print(
            f"{self.__class__.__name__}: {self.name}; "
            f"скорость: {self.speed_kmh} км/ч; "
            f"расход: {self.fuel_per_km} л/км"
        )

    def as_dict(self):
        return {
            'type': self.__class__.__name__,
            'name': self.name,
            'speed_kmh': self.speed_kmh,
            'fuel_per_km': self.fuel_per_km,
        }


class Planer(Aircraft):
    def __init__(self, name, speed_kmh=100):
        super().__init__(name, speed_kmh, 0.0)


class Samolet(Aircraft):
    def __init__(self, name, speed_kmh=800, fuel_per_km=0.8):
        super().__init__(name, speed_kmh, fuel_per_km)


class Raketa(Aircraft):
    def __init__(self, name, speed_kmh=3000, fuel_per_km=5.0):
        super().__init__(name, speed_kmh, fuel_per_km)


if __name__ == '__main__':
    goods = [
        {'title': 'Ковер', 'price': 2000, 'color': 'green'},
        {'title': 'Диван для отдыха', 'price': 5300, 'color': 'black'},
        {'title': 'Стол', 'price': None, 'color': 'white'},
    ]

    print(list(field(goods, 'title')))
    print(list(field(goods, 'title', 'price')))

    aircraft = [
        Planer('Планер А'),
        Samolet('Самолет Б'),
        Raketa('Ракета В'),
    ]

    for a in aircraft:
        a.print_characteristics()
        print('Расход на 100 км:', a.fuel_consumption(100))
        print('Время на 100 км, ч:', a.travel_time(100))

    items = [a.as_dict() for a in aircraft]
    print(list(field(items, 'name')))
    print(list(field(items, 'name', 'speed_kmh')))
