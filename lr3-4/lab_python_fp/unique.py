class Unique:
    def __init__(self, items, **kwargs):
        self.ignore_case = kwargs.get('ignore_case', False)
        self.limit = kwargs.get('n', kwargs.get('limit', None))
        self._items = iter(items)
        self._seen = set()
        self._count = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.limit is not None and self._count >= self.limit:
            raise StopIteration

        while True:
            item = next(self._items)

            key = item.lower() if self.ignore_case and isinstance(item, str) else item

            try:
                hash(key)
            except TypeError:
                key = repr(key)

            if key not in self._seen:
                self._seen.add(key)
                self._count += 1
                return item


if __name__ == '__main__':
    data = [1, 1, 1, 1, 1, 2, 2, 2, 2, 2]
    print(list(Unique(data)))
    print(list(Unique(data, n=1)))

    data2 = ['a', 'A', 'b', 'B', 'a', 'A', 'b', 'B']
    print(list(Unique(data2)))
    print(list(Unique(data2, ignore_case=True)))
    print(list(Unique(data2, ignore_case=True, n=2)))
