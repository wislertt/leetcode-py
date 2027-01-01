---
name: problem-creation
description: Guide for creating a single LeetCode problem - scrape, transform to JSON template, generate files, solve, and verify. Use ONLY when user explicitly requests problem creation, invokes this skill by name, or provides a specific LeetCode problem number/name.
---

# Problem Creation Guide

## Assistant Workflow

When user requests a problem by **number** or **name/slug**, the assistant will:

1. **Scrape** problem data using `uv run lcpy scrape`
2. **Transform** data into proper JSON template format
3. **Include images**: keep each image URL in `raw_content` (`https://assets.leetcode.com/uploads/...`) and check that it loads. An example's image goes in `_readme_examples`, as `![Example N](image_url)\n\n` before the example's code block. An image the description refers to ("shown above") goes at that place in `readme_description`
4. **Create** JSON file in `src/leetcode_py/cli/resources/leetcode/json/problems/{problem_name}.json` (note the `src/` prefix — the non-`src` path silently fails `bake p-gen` with `Warning: JSON file not found`)
5. **Update tags.json5** - If user specifies tags, insert the problem name by [`tags.md`](tags.md)
6. **Generate** problem structure using `bake p-gen -p {problem_name}`
7. **Verify** with `bake lint` - fix template issues in JSON if possible, or manually fix generated files if template limitations
8. **Iterate** if JSON fixes: re-run `bake p-gen -p {problem_name} -f` and `bake lint` until passes to ensure reproducibility
9. **Solve** - Write one optimal solution in the generated class in `leetcode/{problem_name}/solution.py`, then run `bake p-test -p {problem_name}` and `bake lint` until both pass. When an expected value is wrong, fix the JSON, rebuild the files by "Problem folders" in `CODING_STANDARDS.md`, and rerun both checks
10. **Hand over** - Run the checks and list the files to commit, both by "Add one problem with your agent" in `CONTRIBUTING.md`. Commit, push or open a pull request only when the user asks

**If the user gives no problem number or name**, run:

```bash
uv run python scripts/problem_creation/next_problem.py --take 1
```

It prints the next problem as `NUMBER TAG NAME SOURCE`. The source `unscrapable` means a premium problem. The source `new` means the lowest number that no problem list and no problem here has: its tag prints as `none` and its name as `(unknown until scraped)`. No line names the topics, so scrape the problem to learn them.

Read the page beside this file that your problem needs:

- [`special-types.md`](special-types.md): the problem has a tree, a linked list, a trie or its own node class, it is a design or interactive problem, or the user wants several solution classes.
- [`premium.md`](premium.md): the scrape says that the problem is premium.
- [`tags.md`](tags.md): you list a tag in `_tags` or edit `tags.json5`.

## Scraping

```bash
mkdir -p .scratch
uv run lcpy scrape -n 1 > .scratch/scrape_1.json   # by number
uv run lcpy scrape -s "two-sum" > .scratch/scrape_two-sum.json   # by slug
```

Read the saved file, because your tool may cut off long printed output, and `raw_content` holds the image URLs and the full examples.

`Error fetching problem: ...` is a failed lookup, so retry it. JSON with `"python_code": null` is a SQL, shell or JavaScript problem, which this repo does not take.

## JSON Template Format

Required fields for `src/leetcode_py/cli/resources/leetcode/json/problems/{problem_name}.json`:

**Test Cases Format:**

- `test_cases` is `{"list": ["..."]}`, not an array of strings.
- Python code in the JSON (`test_cases` and the `playground_*` fields) has single quotes around its strings, which need no escaping: `s = 'hello'`.
- It has `None` where LeetCode has `null`, as in `([1, None, 2], 3, 1)`. `null` fails the lint with F821.
- Cases cover the edges (empty input, one element, the constraints' limits), duplicates and sorted input, and mixed inputs of growing complexity.
- A recursive solution gets a case at the maximum depth the constraints allow: a depth of 1080 passed every gate and hit Python's recursion limit.

**Every `test_cases` entry is one complete Python tuple in its own parentheses.** The generator copies the entries into the `parametrize` list as they are. Without the parentheses (`'(H)', 'H'`) one entry becomes two cases, and pytest stops with `the number of names (2) must be equal to the number of values (3)`.

**A case near the limits is an expression in a method of its own**: `([1, None] * 5000, 5000, [1, None] * 5000)`. Put these cases in a second entry of `_test_methods`, `test_<name>_near_limits`, with `"test_decorator": ""`, because `@logged_test` prints every argument in full. Give a case with a long string an id, `pytest.param('z' * 400000, 'z' * 400000, id="all-z")`, because pytest prints the string as the id otherwise. See `critical_connections_in_a_network.json`.

**Every string literal with spaces is at most 75 characters, or 70 in a list of lists.** Assert that in the script that writes the JSON. `ruff format` wraps a case between its elements but never splits a string, and a generated line over 100 characters fails the lint (E501). Keep every official example whole: write a longer string as adjacent literals, `('One Billion Two Hundred ' 'Thirty Four Million', 1)`.

**A problem has at least 11 cases**, over all its test methods. `bake check-test-cases` fails fewer and the generator does not warn, so assert `len(test_cases) >= 11` in the script. To reach 11, generate small random inputs and run the reference over them.

**Examples and constraints have one format:**

- An explanation goes inside the code block of its example, on the line after `Output:`, as plain `Explanation: ...`.
- Code in a constraint has backticks, as on LeetCode: ``- `1 <= s.length <= 5 * 10^4` ``. Code that holds `<sup>` or `<sub>` goes in `<code>` instead: `<code>-10<sup>5</sup> <= x</code>`. Take the superscript from `raw_content`, because the scraped `constraints` list drops it (`-105`).

The template below is JSON5 only so that it can hold comments. Write the real file as plain JSON, with no comments, quoted property names and the extension `.json`.

````json5
{
    // REFERENCE PROBLEMS (see src/leetcode_py/cli/resources/leetcode/json/problems/ for complete examples):
    // 1. valid_anagram        - Basic: string parameters, boolean return
    // 2. invert_binary_tree   - Tree: TreeNode imports/parameters
    // 3. merge_two_sorted_lists - LinkedList: ListNode imports/parameters
    // 4. lru_cache           - Design: custom class, multiple methods, operations
    // 5. implement_trie_prefix_tree - Trie: DictTree inheritance

    // === PROBLEM IDENTIFICATION ===
    problem_name: "valid_anagram", // snake_case: used for directory/file names
    solution_class_name: "Solution", // "Solution" for basic problems
    // "LRUCache" for design problems
    // "Trie(DictTree[str])" for inheritance
    problem_number: "242", // LeetCode problem number as string
    problem_title: "Valid Anagram", // Exact title from LeetCode
    difficulty: "Easy", // Easy, Medium, Hard
    topics: "Hash Table, String, Sorting", // Comma-separated topics from LeetCode
    _tags: { list: ["grind-75"] }, // Required: common problem set tags, [] when none
    // Use _tags wrapper for cookiecutter lists

    // === README CONTENT ===
    // Write LeetCode's text as Markdown. The README and the docs site show the same text:
    // - Code: `nums[i] <= n`, with the characters themselves (`<`, not `&lt;`), because code shows an entity as written
    // - Bold **bold**, italic *italic*, lists with `- ` or `1. `, links [text](url)
    // - Images: ![Example](https://assets.leetcode.com/uploads/...)
    // - The only HTML is what Markdown has no form for: 10<sup>4</sup>, a<sub>i</sub>, <u>underline</u>
    // - Code that holds one of those: <code>0 <= a<sub>i</sub> < n</code>, because backticks show the tag as written
    // Check one problem: uv run python scripts/check_descriptions.py {problem_name}
    readme_description: "Given two strings `s` and `t`, return `true` if `t` is an anagram of `s`, and `false` otherwise.",

    _readme_examples: {
        // Use _readme_examples wrapper for cookiecutter lists
        list: [
            { content: '```\nInput: s = "anagram", t = "nagaram"\nOutput: true\n```' },
            { content: '```\nInput: s = "rat", t = "car"\nOutput: false\n```' },
            // For tree problems: Include images
            // { "content": "![Example 1](https://assets.leetcode.com/uploads/2021/02/19/tree1.jpg)\n\n```\nInput: root = [4,2,7,1,3,6,9]\nOutput: [4,7,2,9,6,3,1]\n```" }
        ],
    },

    readme_constraints: "- `1 <= s.length, t.length <= 5 * 10^4`\n- `s` and `t` consist of lowercase English letters.",
    readme_additional: "**Follow up:** What if the inputs contain Unicode characters? How would you adapt your solution to such a case?",

    // === HELPER FUNCTIONS ===
    // New template system uses helper functions for cleaner test organization
    helpers_imports: "", // Empty for basic problems
    // "from leetcode_py import TreeNode" for tree problems
    // "from leetcode_py import ListNode" for linked list problems
    helpers_content: "", // Additional helper content if needed
    helpers_run_name: "is_anagram", // Function name matching main method
    helpers_run_signature: "(solution_class: type, s: str, t: str)",
    // For tree: "(solution_class: type, root_list: list[int | None])"
    // For linked list: "(solution_class: type, list1_vals: list[int], list2_vals: list[int])"
    // For design: "(solution_class: type, operations: list[str], inputs: list[list[int]])"
    helpers_run_body: "    implementation = solution_class()\n    return implementation.is_anagram(s, t)",
    // For tree: "    root = TreeNode[int].from_list(root_list)\n    implementation = solution_class()\n    return implementation.invert_tree(root)"
    // For design: "    cache = None\n    results: list[int | None] = []\n    # ... operation loop ...\n    return results, cache"
    helpers_assert_name: "is_anagram", // Function name matching main method
    helpers_assert_signature: "(result: bool, expected: bool) -> bool",
    // For tree: "(result: TreeNode[int] | None, expected_list: list[int | None]) -> bool"
    // For design: "(result: list[int | None], expected: list[int | None]) -> bool"
    helpers_assert_body: "    assert result == expected\n    return True",
    // For tree: "    expected = TreeNode[int].from_list(expected_list)\n    assert result == expected\n    return True"

    // === SOLUTION TEMPLATE ===
    solution_imports: "", // Empty for basic problems
    // "from leetcode_py import TreeNode" for tree problems
    // "from leetcode_py import ListNode" for linked list problems
    // "from leetcode_py.data_structures import DictTree, RecursiveDict" for trie problems
    solution_contents: "", // Additional content before class definition
    solution_class_content: "", // Content inside class definition (usually empty)

    // === TEST CONFIGURATION ===
    test_imports: "import pytest\nfrom leetcode_py import logged_test\nfrom .helpers import assert_is_anagram, run_is_anagram\nfrom .solution import Solution",
    // For design: "from .solution import LRUCache" instead of Solution
    test_content: "", // Additional test content
    test_class_name: "ValidAnagram", // PascalCase: TestClassName for pytest class
    test_class_content: "    def setup_method(self):\n        self.solution = Solution()",
    // Empty for design problems: ""

    // === SOLUTION METHODS ===
    _solution_methods: {
        // Use _solution_methods wrapper for cookiecutter lists
        list: [
            {
                name: "is_anagram", // snake_case method name
                signature: "(self, s: str, t: str) -> bool", // Full method signature with type hints
                // For tree: "(self, root: TreeNode[int] | None) -> TreeNode[int] | None"
                // For linked list: "(self, list1: ListNode[int] | None, list2: ListNode[int] | None) -> ListNode[int] | None"
                body: "        # TODO: Implement is_anagram\n        return False",
                // For design problems with __init__:
                // { "name": "__init__", "signature": "(self, capacity: int) -> None", "body": "        # TODO: Initialize\n        pass" }
            },
        ],
    },

    // === TEST HELPER METHODS ===
    _test_helper_methods: {
        // Use _test_helper_methods wrapper for cookiecutter lists
        list: [
            { name: "setup_method", parameters: "", body: "self.solution = Solution()" },
            // Empty list for design problems: []
        ],
    },

    // === TEST METHODS ===
    _test_methods: {
        // Use _test_methods wrapper for cookiecutter lists
        list: [
            {
                name: "test_is_anagram", // test_{method_name}
                signature: "(self, s: str, t: str, expected: bool)", // Method signature with type hints
                parametrize: "s, t, expected", // pytest parametrize parameters
                // For tree: "root_list, expected_list"
                // For design: "operations, inputs, expected"
                test_cases: {
                    list: [
                        "('anagram', 'nagaram', True)",
                        "('rat', 'car', False)",
                        "('listen', 'silent', True)",
                        "('hello', 'bello', False)",
                        "('', '', True)",
                        "('a', 'a', True)",
                        "('a', 'b', False)",
                        "('ab', 'ba', True)",
                        "('abc', 'bca', True)",
                        "('abc', 'def', False)",
                        "('aab', 'abb', False)",
                        "('aabbcc', 'abcabc', True)",
                        "('abcd', 'abcde', False)",
                        "('race', 'care', True)",
                        "('elbow', 'below', True)",
                        "('study', 'dusty', True)",
                        "('night', 'thing', True)",
                        "('stressed', 'desserts', True)",
                    ],
                },
                // For tree: {"list": ["([4, 2, 7, 1, 3, 6, 9], [4, 7, 2, 9, 6, 3, 1])", "([2, 1, 3], [2, 3, 1])", "([], [])"]}
                // For design: {"list": ["(['LRUCache', 'put', 'get'], [[2], [1, 1], [1]], [None, None, 1])"]}
                body: "        result = run_is_anagram(Solution, s, t)\n        assert_is_anagram(result, expected)",
                // For tree: "        result = run_invert_tree(Solution, root_list)\n        assert_invert_tree(result, expected_list)"
                // For design: "        result, _ = run_lru_cache(LRUCache, operations, inputs)\n        assert_lru_cache(result, expected)"
            },
        ],
    },

    // === PLAYGROUND NOTEBOOK ===
    playground_imports: "from helpers import run_is_anagram, assert_is_anagram\nfrom solution import Solution",
    // For tree: "from helpers import run_invert_tree, assert_invert_tree\nfrom solution import Solution\nfrom leetcode_py import TreeNode"
    // For design: "from helpers import run_lru_cache, assert_lru_cache\nfrom solution import LRUCache"
    playground_setup: "# Example test case\ns = 'anagram'\nt = 'nagaram'\nexpected = True",
    // For tree: "# Example test case\nroot_list: list[int | None] = [4, 2, 7, 1, 3, 6, 9]\nexpected_list: list[int | None] = [4, 7, 2, 9, 6, 3, 1]"
    // For design: "# Example test case\noperations = ['LRUCache', 'put', 'get']\ninputs = [[2], [1, 1], [1]]\nexpected = [None, None, 1]"
    playground_run: "result = run_is_anagram(Solution, s, t)\nresult",
    // For tree: "result = run_invert_tree(Solution, root_list)\nresult"
    // For design: "result, cache = run_lru_cache(LRUCache, operations, inputs)\nprint(result)\ncache"
    playground_assert: "assert_is_anagram(result, expected)",
    // For tree: "assert_invert_tree(result, expected_list)"
    // For design: "assert_lru_cache(result, expected)"
}
````

## Naming Conventions

- **problem_name**: snake_case (e.g., "two_sum", "valid_palindrome")
    - **GOTCHA — digit-leading names break pytest collection.** A slug like `3sum-smaller` yields `problem_name` `3sum_smaller`, whose package pytest cannot import (`ImportError: attempted relative import with no known parent package`). Fix by spelling it out per repo precedent (`three_sum_smaller`, like `two_sum`/`three_sum`) or, when there is no natural spelling (pure-numeric prefix like `132-pattern`), shifting digits out of leading position: `pattern_132` (precedent `dota2_senate`, `number_of_1_bits`)
- **solution_class_name**: Usually "Solution", except for design problems (e.g., "LRUCache")
- **test_class_name**: PascalCase (e.g., "TwoSum", "ValidPalindrome")
- **method and parameter names**: LeetCode's camelCase name in snake_case (`characterReplacement` → `character_replacement`)

### PascalCase Rules for Properties

When creating JSON properties that use PascalCase (solution_class_name, test_class_name):

- **Acronyms**: Keep all caps (e.g., "LRUCache" not "LruCache")
- **Roman numerals**: Keep all caps (e.g., "ReverseLinkedListII" not "ReverseLinkedListIi")
- **Common patterns**: "BST", "DFS", "BFS", "API", "URL", "HTML", "JSON", "XML"

## Verified expected values

A wrong expected value is the most common cause of a failed QA run, and it costs a full regeneration. Compute each one by running a reference implementation, never by hand.

- Put the reference inside the script that writes the JSON, and assert every value before `json.dump`. Values copied over from a separate script are where the mistakes come in.

```python
for inputs, expected in cases:
    assert ref(*inputs) == expected, ("BAD", inputs, expected)
```

- Bound the reference: memoize exponential recursion, and iterate over the positions that matter, never over the size of a value (a wall 10^9 wide). Run a brute force only on inputs it can finish.
- In that script, assert that each hand-made input meets the constraints: value ranges, and structure such as a square grid or strictly increasing rows. Drop or reshape an input that does not, even when its expected value looks right: it crashes the solution and looks like a solution bug.
- When the answer turns on a boundary (a point on a circle, three points in a line), decide it in exact numbers (`int`, `math.isqrt`, `Fraction`), in the reference and in the solution, and add cases just inside and just outside: a float tolerance passes random inputs and fails near-tangent ones.
- When the statement promises one unique answer, assert that the input has only one. For "the k closest values" (272), the k-th and the next candidate must differ in distance.
- For "return any of them", and for an order the statement leaves open (the children of a node in 1516), the assert helper checks that the answer is valid and has the right length, never equality (see `largest_divisible_subset.json` and `course_schedule_ii.json`).

## Reading `bake lint` output

`bake lint` is repo-wide, not problem-scoped. Run it once and read the saved output twice:

```bash
L=$(bake lint 2>&1); echo "$L" | grep -cE "❌|failed"; echo "$L" | grep -cE "^Found [0-9]+ error"
# both counts must be 0. Do NOT grep for `error` — it false-positives on the
# `--error-on-warning` flag echoed in output. The second grep catches ruff's
# `Found N errors.` summary line, which the first grep misses.
```

## Solutions that pass the lint the first time

In `solution.py`:

- Replace the stub's `# Time: O(?)` and `# Space: O(?)` above the method: they are your complexity comments.
- In a `re` pattern, `\d` and `\w` in place of `[0-9]` and `[A-Za-z0-9_]`: SonarCloud flags the classes. Both also match non-ASCII characters, so input not limited to ASCII needs `flags=re.ASCII`.
- `zip(..., strict=True)` (B905), `itertools.pairwise(xs)` for successive pairs in place of `zip(xs, xs[1:])` (RUF007), and no variable named `l`, `I` or `O` (E741).
- A constant list on the class is a tuple or a `typing.ClassVar` (RUF012): `BELOW_20: tuple[str, ...] = (...)`.
- `del` a parameter the solution does not read, and one `extend` for consecutive `append` calls: SonarCloud flags both, and `batch.py finish` refuses them.
- `mod = 1_000_000_007` in lowercase inside a method (N806).
- One condition in place of nested `if`s (SIM102).
- Comments in plain ASCII (`alpha`, not the Greek letter, RUF003) and under 100 characters (E501). A complexity comment is tight and has a term for every input and every step, sorting, building the output and each slice copy (`s[i:]` is O(n) time and space) included, because no check reads it. Union-find is alpha(n) only with both path compression and union by rank or size.
- Annotate a local list with the full return element type, `list[TreeNode[int] | None]`, because ty rejects `list[TreeNode[int]]` in its place.
- In a DP that returns `int`, use an int sentinel such as `-1`. `float('-inf')` turns every value derived from it into a `float`.
- Start a nested `dfs(node: TreeNode[int] | None)` with `if node is None: return`, because ty reports each `node.val`, `node.left` and `node.right` without it.

In the helper code of the JSON (`helpers_content`, `helpers_assert_body`):

- Unpack in place of adding lists, here and in `test_cases`: `[node.val, *left, *right]`, `[0, *[1] * 5]` (RUF005).
- A `def` with a return type in place of a lambda with a name (E731).
- Filter `None` into a new list, `roots = [t for t in result if t is not None]`, and assert equal length. ty does not narrow the elements from `assert all(x is not None ...)`.
- Copy an element to a local before the check, `v = vals[i]; assert v is not None`, because ty does not narrow `vals[i]`.
