from collections import OrderedDict
from dataclasses import dataclass
from datetime import date
from threading import RLock
from time import monotonic


@dataclass(frozen=True)
class ScheduleKey:
    specialist_id: int | None
    service_id: int
    day: date | None
    limit: int

    def label(self):
        specialist = self.specialist_id or 'all'
        day = self.day.isoformat() if self.day else 'all'
        return f'ilya_safronov:slots:{specialist}:{self.service_id}:{day}:{self.limit}'


class ScheduleCache:
    def __init__(self, *, capacity=256, ttl=60):
        self.lock = RLock()
        self.data = OrderedDict()
        self.capacity = capacity
        self.ttl = ttl
        self.generation = 0

    def read(self, key):
        with self.lock:
            hit = self.data.pop(key, None)
            if hit is not None and hit[0] > monotonic():
                self.data[key] = hit
                return hit[1], self.generation
            return None, self.generation

    def save(self, key, value, generation):
        with self.lock:
            if generation != self.generation:
                return
            self.data[key] = (monotonic() + self.ttl, value)
            self.data.move_to_end(key)
            if len(self.data) > self.capacity:
                self.data.popitem(last=False)

    def invalidate(self, specialist_id):
        with self.lock:
            self.generation += 1
            for key in list(self.data):
                if key.specialist_id in (None, specialist_id):
                    del self.data[key]

    def clear(self):
        with self.lock:
            self.generation += 1
            self.data.clear()

    def snapshot(self):
        with self.lock:
            now = monotonic()
            return {key.label(): value for key, (expires, value) in self.data.items() if expires > now}
