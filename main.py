import pytest
from calculator import add, subtract, multiply, divide

# 基本测试
def test_add():
    assert add(2, 3) == 5
    assert add(-1, 1) == 0
    assert add(0, 0) == 0

def test_subtract():
    assert subtract(5, 3) == 2
    assert subtract(3, 5) == -2
    assert subtract(0, 0) == 0

# 参数化测试（一次测试多个输入组合）
@pytest.mark.parametrize("a, b, expected", [
    (2, 3, 6),
    (-2, 3, -6),
    (0, 5, 0),
    (5, 0, 0),
])
def test_multiply(a, b, expected):
    assert multiply(a, b) == expected

# 异常测试
def test_divide_normal():
    assert divide(6, 2) == 3
    assert divide(-6, 2) == -3

def test_divide_by_zero():
    with pytest.raises(ValueError) as excinfo:
        divide(5, 0)
    # 验证异常信息
    assert "除数不能为0" in str(excinfo.value)

# 跳过测试（条件不满足时）
@pytest.mark.skip(reason="暂时不需要测试这个功能")
def test_unfinished_feature():
    # 未完成的功能测试
    pass