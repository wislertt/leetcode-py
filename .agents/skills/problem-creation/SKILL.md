---
name: problem-creation
description: Guide for creating a single LeetCode problem - scrape, transform to JSON template, generate files, solve, and verify. Use ONLY when user explicitly requests problem creation, invokes this skill by name, or provides a specific LeetCode problem number/name.
---

# Problem Creation Guide

## Assistant Workflow

When user requests a problem by **number** or **name/slug**, the assistant will:

1. **Scrape** problem data using `uv run lcpy scrape`
2. **Transform** data into proper JSON template format
3. **CRITICAL: Include images** - Extract image URLs from scraped data and add to `_readme_examples` with format: `![Example N](image_url)\n\n` before code blocks
    - Check scraped data for image URLs in the `raw_content` field
    - Look for patterns: `https://assets.leetcode.com/uploads/...` or `<img alt="" src="..." />`
    - Common patterns: `kthtree1.jpg`, `kthtree2.jpg`, `clone_graph.png`, `container.jpg`
    - Images provide crucial visual context, especially for tree and graph problems
    - Always verify images are included in `_readme_examples` and accessible
4. **Create** JSON file in `src/leetcode_py/cli/resources/leetcode/json/problems/{problem_name}.json` (note the `src/` prefix — the non-`src` path silently fails `bake p-gen` with `Warning: JSON file not found`)
5. **Update tags.json5** - If user specifies tags, insert the problem name by [`tags.md`](tags.md)
6. **Generate** problem structure using `bake p-gen`
7. **Update @bakefile.py** - Set `problem = "{problem_name}"` on the `MyBakebook` class to the newly created problem name for easier `bake` command usage
8. **Verify** with `bake lint` - fix template issues in JSON if possible, or manually fix generated files if template limitations
9. **Iterate** if JSON fixes: re-run `bake p-gen -p {problem_name} -f` and `bake lint` until passes to ensure reproducibility
10. **Solve** - Write one optimal solution in the generated class in `leetcode/{problem_name}/solution.py`, then run `bake p-test -p {problem_name}` and `bake lint` until both pass. When an expected value is wrong, fix the JSON, run `uv run python scripts/problem_creation/batch.py regenerate {problem_name}`, which keeps `solution.py` where `bake p-gen -f` overwrites it with a stub, and rerun both checks

**If the user gives no problem number or name**, run:

```bash
uv run python scripts/problem_creation/next_problem.py --take 1
```

It prints the next problem as `NUMBER TAG NAME SOURCE`. The source `unscrapable` means a premium problem.

Read the page beside this file that your problem needs:

- [`special-types.md`](special-types.md): the problem has a tree, a linked list, a trie or its own node class, it is a design or interactive problem, or the user wants several solution classes.
- [`premium.md`](premium.md): the scrape says that the problem is premium.
- [`tags.md`](tags.md): you set `_tags` or edit `tags.json5`.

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

**CRITICAL: Use single quotes for Python strings in playground fields to avoid JSON escaping issues with Jupyter notebooks.**

**JSON Escaping Rules:**

- `playground_test_case`: Use single quotes for string literals (e.g., `s = 'hello'` not `s = "hello"`)
- `playground_execution`: Use single quotes for string literals
- `playground_assertion`: Use single quotes for string literals
- Double quotes in JSON + cookiecutter + Jupyter notebook = triple escaping issues

**Test Cases Format:**

- `test_cases`: Use structured format with `{"list": ["..."]}` instead of string arrays
- Each test case should be a string representation of the tuple/parameters
- Example: `{"list": ["('input1', 'input2', expected)", "('input3', 'input4', expected)"]}`

**Every `test_cases` entry is one complete Python tuple literal.** The generator parses it with `ast.literal_eval`, and splits an entry without its own parentheses (`'(H)', 'H'`) into loose values. pytest then stops with `the number of names (2) must be equal to the number of values (3)`.

**Every generated test line fits in 100 characters.** The generator puts each case on its own line, with 16 spaces, quotes and a comma around it, so keep an entry under about 80 characters and assert that in the script that writes the JSON. When a case does not fit, use a shorter one that covers the same thing: `(1000000001, 'One Billion One')` covers the billions. Dropping the spaces after commas can fit a borderline case, but keep the spaces inside string literals, or the expected value changes.

**The list has at least 12 cases.** The generator does not warn about fewer, so assert `len(test_cases) >= 12` in the script. To reach 12, generate small random inputs and run the reference over them.

**Examples and constraints have one format:**

- An explanation goes inside the code block of its example, on the line after `Output:`, as plain `Explanation: ...`.
- Code in a constraint has backticks, as on LeetCode: ``- `1 <= s.length <= 5 * 10^4` ``.

**IMPORTANT: Create actual JSON files, not JSON5**

The template below uses JSON5 format with comments for documentation purposes only. When creating the actual `.json` file, you must:

1. **Remove all comments** (lines starting with `//`)
2. **Use proper JSON syntax** with quoted property names
3. **Save as `.json` file** (not `.json5`)

**Template with comments (JSON5 format for reference only):**

````json5
{
    // ============================================================================
    // COMPREHENSIVE LEETCODE TEMPLATE EXAMPLE
    // ============================================================================
    // This example demonstrates ALL template patterns using valid_anagram as base
    // with comprehensive comments showing variations for different problem types.
    //
    // REFERENCE PROBLEMS (see src/leetcode_py/cli/resources/leetcode/json/problems/ for complete examples):
    // 1. valid_anagram        - Basic: string parameters, boolean return
    // 2. invert_binary_tree   - Tree: TreeNode imports/parameters
    // 3. merge_two_sorted_lists - LinkedList: ListNode imports/parameters
    // 4. lru_cache           - Design: custom class, multiple methods, operations
    // 5. implement_trie_prefix_tree - Trie: DictTree inheritance
    // ============================================================================

    // === PROBLEM IDENTIFICATION ===
    problem_name: "valid_anagram", // snake_case: used for directory/file names
    solution_class_name: "Solution", // "Solution" for basic problems
    // "LRUCache" for design problems
    // "Trie(DictTree[str])" for inheritance
    problem_number: "242", // LeetCode problem number as string
    problem_title: "Valid Anagram", // Exact title from LeetCode
    difficulty: "Easy", // Easy, Medium, Hard
    topics: "Hash Table, String, Sorting", // Comma-separated topics from LeetCode
    _tags: { list: ["grind-75"] }, // Optional: common problem set tags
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
    // CRITICAL: Use single quotes for Python strings to avoid JSON escaping issues with Jupyter notebooks
    // Double quotes in JSON + cookiecutter + Jupyter notebook = triple escaping issues
    // ALWAYS use single quotes: s = 'hello', not s = "hello"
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
- **method_name**: snake_case (e.g., "two_sum", "is_palindrome", "character_replacement")
- **parameters**: Use snake_case for all parameter names

**CRITICAL: Method Naming Convention**

- Always convert LeetCode method names from camelCase to snake_case
- Example: `characterReplacement` → `character_replacement`
- Example: `isSubtree` → `is_subtree`
- Example: `countSubstrings` → `count_substrings`
- This ensures Python convention compliance and consistency across the codebase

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

- Bound the reference: memoize exponential recursion, and iterate over the positions that matter, never over the size of a value (a wall 10^9 wide).
- Check hand-made inputs against the constraints: value ranges, and structure such as a square grid. A forbidden input crashes the solution and looks like a solution bug.
- When the statement promises one unique answer, assert that the input has only one. For "the k closest values" (272), the k-th and the next candidate must differ in distance.
- For "return any of them", the assert helper checks that the answer is valid and has the right length, never equality (see `largest_divisible_subset.json` and `course_schedule_ii.json`).

## Generation Commands

```bash
# Generate problem
bake p-gen -p {problem_name}

# Regenerate before the solution is written (-f replaces solution.py with a stub)
bake p-gen -p {problem_name} -f
# Regenerate after it is written (keeps solution.py)
uv run python scripts/problem_creation/batch.py regenerate {problem_name}

# Test specific problem (uses MyBakebook.problem field from bakefile.py by default)
bake p-test
# Or specify problem explicitly:
bake p-test -p {problem_name}

# Lint entire project (faster with ty)
bake lint
```

## Reading `bake lint` output

While creating a problem in a batch, do not run `bake lint`. The batch prompt gives the checks for its own problem.

`bake lint` is repo-wide (~2min), not problem-scoped. Run it once and read the saved output twice:

```bash
L=$(bake lint 2>&1); echo "$L" | grep -cE "❌|failed"; echo "$L" | grep -cE "^Found [0-9]+ error"
# both counts must be 0. Do NOT grep for `error` — it false-positives on the
# `--error-on-warning` flag echoed in output. The second grep catches ruff's
# `Found N errors.` summary line, which the first grep misses.
```

## Solutions that pass the lint the first time

In `solution.py`:

- `zip(..., strict=True)` (B905), and no variable named `l`, `I` or `O` (E741).
- A constant list on the class is a tuple or a `typing.ClassVar` (RUF012): `BELOW_20: tuple[str, ...] = (...)`.
- `mod = 1_000_000_007` in lowercase inside a method (N806).
- One condition in place of nested `if`s (SIM102).
- Comments in plain ASCII (`alpha`, not the Greek letter, RUF003) and under 100 characters (E501). Shorten a complexity comment that lists every method.
- Annotate a local list with the full return element type, `list[TreeNode[int] | None]`, because ty rejects `list[TreeNode[int]]` in its place.
- In a DP that returns `int`, use an int sentinel such as `-1`. `float('-inf')` turns every value derived from it into a `float`.
- Start a nested `dfs(node: TreeNode[int] | None)` with `if node is None: return`, because ty reports each `node.val`, `node.left` and `node.right` without it.

In the helper code of the JSON (`helpers_content`, `helpers_assert_body`):

- Unpack in place of adding lists: `[node.val, *left, *right]` (RUF005).
- A `def` with a return type in place of a lambda with a name (E731).
- Filter `None` into a new list, `roots = [t for t in result if t is not None]`, and assert equal length. ty does not narrow the elements from `assert all(x is not None ...)`.
- Copy an element to a local before the check, `v = vals[i]; assert v is not None`, because ty does not narrow `vals[i]`.
