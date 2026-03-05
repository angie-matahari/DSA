from valid_parentheses import Solution1, Solution2, Solution3


def test_non_stack_solution():
    sol = Solution1()
    assert sol.isValid('()') is True
    assert sol.isValid('()[]{}') is True
    assert sol.isValid('(]') is False
    assert sol.isValid('([])') is True
    assert sol.isValid('{[()]}') is True
    # below test case fails because there is balance but it is not ordered
    assert sol.isValid('{[}]') is False


def test_stack_solution():
    sol = Solution2()
    assert sol.isValid('()') is True
    assert sol.isValid('()[]{}') is True
    assert sol.isValid('(]') is False
    assert sol.isValid('([])') is True
    assert sol.isValid('{[()]}') is True
    assert sol.isValid('{[}]') is False
    assert sol.isValid('{[()]]}') is False


def test_improved_stack_solution():
    sol = Solution3()
    assert sol.isValid('()') is True
    assert sol.isValid('()[]{}') is True
    assert sol.isValid('(]') is False
    assert sol.isValid('([])') is True
    assert sol.isValid('{[()]}') is True
    assert sol.isValid('{[}]') is False
    assert sol.isValid('{[()]]}') is False
