goods_info={}
def add_goods_info():
    name=input("请输入商品名:")
    if name in goods_info:
        print("该商品已添加")
        return
    price=float(input("请输入该商品的价格:"))
    num=int(input("请输入该商品的数量:"))
    goods_info[name]={'price':price,'num':num}
    print("该商品已添加")
def calc_order(goods_info,coupon=0,points=0,freight=0):
    prices=[]
    for goods,info in goods_info.items():
        goods_price=info['price']*info['num']
        print(f"价格:{goods_price}")
        prices.append(goods_price)
    all_prices=sum(prices)
    print(f"这是购买商品的总价{all_prices}")
    points_money=points//100
    if all_prices==0:
        print("商品金额为0，没有购买物品")
        return 0
    elif 0 < all_prices < 5000:
        print("商品金额不满足5000，不能使用优惠券和积分抵扣")
        return all_prices + freight
    elif coupon > all_prices or points_money > all_prices:
        print("优惠券大于商品金额或积分抵扣金额大于商品金额，不能使用优惠券")
        return all_prices
    else:
        dis_price=all_prices - coupon - points_money + freight
        print(f"抵扣完价格为{dis_price}")
        return dis_price
while True:
    print("======选择列表======")
    print("1.选择商品")
    print("2.计算价格")
    print("0.退出")
    choice=input("请输入你的选择:")
    match choice:
        case "1":
            add_goods_info()
        case "2":
            if not goods_info:
                print("购物车是空的，先去添加商品")
                continue
            coupon = float(input("优惠券面额（没有就输 0）："))
            points = int(input("使用积分（没有就输 0）："))
            freight = float(input("运费："))
            calc_order(goods_info, coupon, points, freight)
        case "0":
            print("感谢您使用，再见！！")
            break
        case _:
            print("选择有误，请重新选择")




