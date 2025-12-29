from advanced_lib.generators import batch_generator, fibonacci

def test_batch_generator():
    data = range(10)
    batches = list(batch_generator(data, 3))
    assert batches == [[0,1,2],[3,4,5],[6,7,8],[9]]

def test_fibonacci():
    fib = fibonacci()
    assert [next(fib) for _ in range(5)] == [0,1,1,2,3]
