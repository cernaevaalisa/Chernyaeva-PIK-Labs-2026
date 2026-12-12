import json
import os
import random
import sys

try:
    from .print_result import print_result
    from .cm_timer import cm_timer_1
    from .unique import Unique
except ImportError:
    from print_result import print_result
    from cm_timer import cm_timer_1
    from unique import Unique


def _title(item):
    """Достаёт название вакансии из любого места структуры."""
    if not isinstance(item, dict):
        return ''
    for key in ('job-name', 'name', 'title', 'profession', 'position', 'vacancy', 'job'):
        v = item.get(key)
        if isinstance(v, str) and v.strip():
            return v.strip()
    return ''


@print_result
def f1(arg):
    return sorted(
        Unique(_title(item) for item in arg if _title(item)),
        key=lambda x: (-len(x), x.lower())
    )


@print_result
def f2(arg):
    return list(filter(lambda x: x.lower().startswith(('программист', 'разработчик')), arg))


@print_result
def f3(arg):
    return list(map(lambda x: x + ' с опытом работы с Python', arg))


@print_result
def f4(arg):
    random.seed(42)
    titles = list(arg)
    salaries = [random.randint(100000, 200000) for _ in titles]
    result = [f"{t} — {s} руб." for t, s in zip(titles, salaries)]
    if salaries:
        result.append(f"Средняя зарплата: {round(sum(salaries) / len(salaries))} руб.")
    return result


if __name__ == '__main__':
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(__file__), 'data_light.json')

    with open(path, encoding='utf-8') as f:
        data = json.load(f)

    if isinstance(data, dict):
        data = data.get('items', [])

    with cm_timer_1():
        f4(f3(f2(f1(data))))
