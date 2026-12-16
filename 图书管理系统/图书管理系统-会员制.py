import json
from abc import ABC,abstractmethod
    #书籍类
class Book:
    def __init__(self,book_id,title,author,total_num):
        self.book_id=book_id
        self.title=title
        self.author=author
        self.total_num=total_num
        self.__available_num = total_num  #可用数量

        #借阅图书
    def borrow_book(self):
        if self.__available_num >0:
            self.__available_num -= 1
            return True
        return False
    #归还图书
    def return_book(self):
        self.__available_num += 1
        return True

    def get_available_num(self):
        return self.__available_num

#会员类
class Member(ABC):
    def __init__(self,member_id,name,password):
        self.member_id=member_id
        self.name=name
        self.__password=password  #私有密码
        self.__borrow_books=[]    #借阅书籍列表
    #借阅图书
    def borrow_num(self,book:Book):
        if len(self.__borrow_books) >= self.get_max_books():
            print("您已超过最大借阅数量，借阅失败!!")
            return False
        if book.borrow_book():
            self.__borrow_books.append(book)
            print(f"{self.name}已成功借阅图书{book.title}")
        else:
            print(f"借阅失败，图书{book.title}已被借完")
            return False

    # 获取会员借阅最大数量（需在子类实现）
    @abstractmethod
    def get_max_books(self) -> int:
        pass

    #归还图书
    def return_book(self,book:Book):
        if book in self.__borrow_books:
            book.return_book()
            self.__borrow_books.remove(book)
            print(f"{self.name}已成功归还{book.title}")
        else:
            print(f"归还失败,您没有借阅{book.title}")

    def get_password(self):
        return self.__password

    def get_borrowed_books(self):
        return self.__borrow_books

#普通会员(子类)
class NormalMember(Member):
    def get_max_books(self) -> int:
        return 3

#VIP会员(子类)
class VipMember(Member):
    def __init__(self,member_id,name,password,vip_level):
        super().__init__(member_id,name,password)
        self.vip_level=vip_level

    def get_max_books(self) -> int:
        return 6 + self.vip_level

#图书馆管理系统
class LibrarySystem:
    def __init__(self):
        self.books={}
        self.members={}
        self.current_member:Member|None = None      #当前登录对象
        # 加载数据（书籍，会员）
        self.load_books_data()
        self.load_members_data()

    def load_books_data(self):
        with open("data/books.json","r",encoding="utf-8") as f:
            books_data=json.load(f)
            for book in books_data:
                self.books[book['编号']]=Book(book['编号'],book['标题'],book['作者'],book['数量'])
        print(f"书籍数据加载成功，共 {len(self.books)} 本")

    def load_members_data(self):
        with open("data/members.json","r",encoding="utf-8") as f:
            members_data=json.load(f)
            for member in members_data:
                if member['卡号'].startswith('N'):
                    self.members[member['卡号']]=NormalMember(member['卡号'],member['姓名'],member['密码'])
                elif member ['卡号'].startswith('V'):
                    self.members[member['卡号']] = VipMember(member['卡号'], member['姓名'], member['密码'],member['会员等级'])
        print(f"会员数据加载成功，共 {len(self.members)} 人")

    def login(self):
        while True:
            print("【登录】")
            member_id=input("请输入会员卡号:")
            password=input("请输入密码:")
            if member_id not in self.members:
                print("登录失败，卡号不存在")
                continue
            member=self.members[member_id]
            if member.get_password()==password:
                print(f"登陆成功，欢迎您，{member.name}")
                self.current_member = member
                return True
            else:
                print("密码错误，登陆失败")
                continue

    #借阅图书
    def borrow_book(self):
        # 1.展示当前的图书馆列表
        for book in self.books.values():
            print(f"编号:{book.book_id},标题:{book.title},作者:{book.author},总数:{book.total_num},可用:{book.get_available_num()}")
        book_id=input("请输入图书编号:")
        # 2.获取用户输入的图书编号，执行借阅操作
        if book_id not in self.books:
            print("您借阅的图书不存在，借阅失败")
            return
        self.current_member.borrow_num(self.books[book_id])

    #归还图书
    def return_book(self):
    # 1.展示出当前会员的借阅列表
        borrowed_books=self.current_member.get_borrowed_books()
        print("【已经借阅的图书列表】:")
        for book in borrowed_books:
            print(f"编号:{book.book_id},标题:{book.title}")

        # 2.获取用户输入的图书编号，执行归还操作
        book_id=input("请输入你要归还的图书编号:")
        if book_id not in self.books:
            print("还书失败，图书编号不存在")
            return
        self.current_member.return_book(self.books[book_id])

    # 查看借阅
    def show_borrowed_book(self):
        borrowed_books = self.current_member.get_borrowed_books()
        if len(borrowed_books) > 0:
            print("【已经借阅的图书列表:】")
            for book in borrowed_books:
                print(f"编号:{book.book_id},标题:{book.title}")
        else:
            print("您没有借阅任何一本图书")

    def run(self):
        if self.login():
            while True:
                print("\n1.借阅图书")
                print("2.归还图书")
                print("3.查看借阅")
                print("4.退出")
                choice = input("请选择操作(1-4):")
                match choice:
                    case "1":
                        self.borrow_book()
                    case "2":
                        self.return_book()
                    case "3":
                        self.show_borrowed_book()
                    case "4":
                        print("bye~")
                        break
                    case _:
                        print("输入有误，请输入1-4之间的数")

if __name__ == '__main__':
    ls=LibrarySystem()
    ls.run()

