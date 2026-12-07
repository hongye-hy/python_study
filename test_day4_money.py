# 1.业务逻辑
def check_money(money):
    try:
        money=float(money)
        if money<0.01 or money>200:
            return "金额不合法"
        else:
            return "金额合法"
    except Exception:
        return "输入的不是数字"
# 2.用Pytest的方式写测试用例
def test_money_legal():
    # 测试合法的金额
    assert check_money(100)=="金额合法"
    assert check_money(0.01)=="金额合法"
    assert check_money(200)=="金额合法"

def test_money_illegal():
    # 测试不合法的金额
    assert check_money(0)=="金额不合法"
    assert check_money(200.01)=="金额不合法"    

def test_money_exception():
    # 测试异常输入
    assert check_money("abc")=="输入的不是数字"