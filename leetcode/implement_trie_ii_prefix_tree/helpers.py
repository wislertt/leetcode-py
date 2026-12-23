def run_trie_operations(solution_class: type, operations: list[str], inputs: list[list[str]]):
    trie = None
    results: list[int | None] = []
    for i, op in enumerate(operations):
        if op == "Trie":
            trie = solution_class()
            results.append(None)
        elif op == "insert" and trie is not None:
            trie.insert(inputs[i][0])
            results.append(None)
        elif op == "count_words_equal_to" and trie is not None:
            results.append(trie.count_words_equal_to(inputs[i][0]))
        elif op == "count_words_starting_with" and trie is not None:
            results.append(trie.count_words_starting_with(inputs[i][0]))
        elif op == "erase" and trie is not None:
            trie.erase(inputs[i][0])
            results.append(None)
    return results, trie


def assert_trie_operations(result: list[int | None], expected: list[int | None]) -> bool:
    assert result == expected
    return True
