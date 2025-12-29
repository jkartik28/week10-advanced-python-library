from typing import Iterator, List, Any

def batch_generator(data: Iterator[Any], batch_size: int) -> Iterator[List[Any]]:
    batch = []
    for item in data:
        batch.append(item)
        if len(batch) == batch_size:
            yield batch
            batch = []
    if batch:
        yield batch


def fibonacci() -> Iterator[int]:
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b
