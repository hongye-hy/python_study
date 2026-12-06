def check_money(money):
    try:
        money=float(money)
        if(money<0.01 or money>200):
            print("金额不合法")
        else:
            print("金额合法")
    except Exception as e:
        print("输入的不是数字")
        #print(type(money))
check_money("abc")
check_money(500)