import next_problem
import pytest


def test_a_list_that_runs_out_leaves_the_other_lists_in_the_queue(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    lists = {"short": [(1, "One")], "long": [(2, "Two"), (3, "Three")]}
    monkeypatch.setattr(next_problem, "available_lists", lists)
    monkeypatch.setattr(next_problem, "get_existing_problems", set)
    monkeypatch.setattr(next_problem, "get_unscrapable_queue", list)
    monkeypatch.setattr(next_problem, "get_unscrapable_numbers", set)
    monkeypatch.setattr(next_problem, "get_non_python_numbers", set)

    picks = next_problem.get_next_problems(4)

    assert [pick["problem_number"] for pick in picks] == [1, 2, 3, 4]
