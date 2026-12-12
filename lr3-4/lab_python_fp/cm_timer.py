import time
from contextlib import contextmanager


class cm_timer_1:
    def __enter__(self):
        self.start = time.perf_counter()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        elapsed = time.perf_counter() - self.start
        print(f"time: {elapsed:.1f}")


@contextmanager
def cm_timer_2():
    start = time.perf_counter()
    try:
        yield
    finally:
        elapsed = time.perf_counter() - start
        print(f"time: {elapsed:.1f}")


if __name__ == '__main__':
    with cm_timer_1():
        time.sleep(0.5)

    with cm_timer_2():
        time.sleep(0.5)
