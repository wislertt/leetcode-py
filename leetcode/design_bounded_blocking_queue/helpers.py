from functools import partial
from queue import SimpleQueue
from threading import Condition, Thread


def has_finished(enqueued: list[int], dequeued: list[int], counts: tuple[int, int]) -> bool:
    return (len(enqueued), len(dequeued)) == counts


def run_bounded_blocking_queue(
    solution_class: type,
    producers: int,
    consumers: int,
    operations: list[str],
    inputs: list[list[int]],
) -> list[int]:
    capacity = inputs[0][0]
    queue = solution_class(capacity)
    enqueued: list[int] = []
    dequeued: list[int] = []
    changed = Condition()

    def produce(tasks: SimpleQueue[list[int] | None]) -> None:
        while (args := tasks.get()) is not None:
            queue.enqueue(args[0])
            with changed:
                enqueued.append(args[0])
                changed.notify_all()

    def consume(tasks: SimpleQueue[list[int] | None]) -> None:
        while tasks.get() is not None:
            element = queue.dequeue()
            with changed:
                dequeued.append(element)
                changed.notify_all()

    producer_tasks: list[SimpleQueue[list[int] | None]] = [SimpleQueue() for _ in range(producers)]
    consumer_tasks: list[SimpleQueue[list[int] | None]] = [SimpleQueue() for _ in range(consumers)]
    # Daemon threads, so a deadlocked solution fails the test and does not hang it
    for tasks in producer_tasks:
        Thread(target=produce, args=(tasks,), daemon=True).start()
    for tasks in consumer_tasks:
        Thread(target=consume, args=(tasks,), daemon=True).start()

    puts = gets = 0
    finished = (0, 0)
    for operation, args in zip(operations[1:], inputs[1:], strict=True):
        if operation == "enqueue":
            producer_tasks[puts % producers].put(args)
            puts += 1
        else:
            consumer_tasks[gets % consumers].put(args)
            gets += 1
        before = finished
        finished = (min(puts, gets + capacity), min(puts, gets))
        with changed:
            assert changed.wait_for(partial(has_finished, enqueued, dequeued, finished), 5), (
                f"{operation}: finished {(len(enqueued), len(dequeued))} calls, not {finished}"
            )
            if finished == before:
                changed.wait(0.02)
                assert has_finished(enqueued, dequeued, finished), f"{operation} did not block"
    for tasks in [*producer_tasks, *consumer_tasks]:
        tasks.put(None)
    return [*dequeued, queue.size()]


def assert_bounded_blocking_queue(
    result: list[int], expected: list[int], producers: int, consumers: int
) -> bool:
    if producers == consumers == 1:
        assert result == expected
    else:
        assert sorted(result[:-1]) == sorted(expected[:-1])
        assert result[-1] == expected[-1]
    return True
