import datetime

# 使用一个列表来存储所有的交易记录
# 每条记录是一个字典，包含 'type', 'amount', 'description', 'date'
transactions = []

def add_transaction(trans_type, amount, description):
    """向记录列表中添加一条新的交易"""
    transaction = {
        "type": trans_type,
        "amount": amount,
        "description": description,
        "date": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    transactions.append(transaction)
    print(f"已成功添加 {trans_type}: 金额 ¥{amount}, 描述: '{description}'")

def view_transactions():
    """打印所有交易记录"""
    if not transactions:
        print("\n没有找到任何交易记录。")
        return
    
    print("\n--- 所有交易记录 ---")
    for i, t in enumerate(transactions):
        print(f"{i+1}. [{t['date']}] - {t['type']} | 金额: ¥{t['amount']} | 描述: {t['description']}")
    print("--------------------\n")

def get_balance():
    """计算并打印当前余额"""
    income = sum(t['amount'] for t in transactions if t['type'] == '收入')
    expense = sum(t['amount'] for t in transactions if t['type'] == '支出')
    balance = income - expense
    
    print("\n--- 账户概览 ---")
    print(f"总收入: ¥{income}")
    print(f"总支出: ¥{expense}")
    print(f"当前余额: ¥{balance}")
    print("---------------\n")


def main():
    """主程序循环，提供用户菜单选项"""
    print("欢迎使用个人记账本！")
    
    while True:
        print("\n请选择您要进行的操作:")
        print("1. 添加一笔交易")
        print("2. 查看所有交易记录")
        print("3. 查询当前余额")
        print("4. 退出程序")
        
        choice = input("请输入选项 (1-4): ")
        
        if choice == '1':
            trans_type = input("请选择类型 (收入/支出): ")
            # 这里可以加入简单的输入验证
            if trans_type not in ['收入', '支出']:
                print("无效的类型，请输入'收入'或'支出'。")
                continue
            
            try:
                amount = float(input("请输入金额: "))
                if amount <= 0:
                    print("金额必须大于0。")
                    continue
            except ValueError:
                print("无效的金额，请输入一个数字。")
                continue
            
            description = input("请输入描述: ")
            
            add_transaction(trans_type, amount, description)
            
        elif choice == '2':
            view_transactions()
            
        elif choice == '3':
            get_balance()
            
        elif choice == '4':
            print("感谢您的使用，再见！")
            break
            
        else:
            print("无效的选项，请重新选择。")


# 当直接运行此脚本时，执行main函数
if __name__ == "__main__":
    main()