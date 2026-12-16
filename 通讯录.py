import json
class Contact:
    def __init__(self,name,phone,note):
        self.name=name
        self.phone=phone
        self.note=note
    def show(self):
        print(f"姓名:{self.name},电话:{self.phone},备注:{self.note}")
    def to_dict(self):
        return{"phone":self.phone,"note":self.note}
class AddressBook:
    def __init__(self):
        self.contacts={}
    def add(self,name,phone,note=""):
        if name in self.contacts:
            print("该联系人已存在")
            return False
        self.contacts[name]=Contact(name,phone,note)
        print(f"已添加{name}")
        return True
    def find(self,name):
        return self.contacts.get(name)
    def delete(self,name):
        if name not in self.contacts:
            print("该联系人不存在")
            return False
        self.contacts.pop(name)
        print(f"{name}已删除")
        return True
    def show_all(self):
        if not self.contacts:
            print("通讯录为空")
            return
        print(f"共{len(self.contacts)}位联系人")
        for c in self.contacts.values():
            c.show()
    def save(self,filename="contacts.json"):
        data={}
        for name,c in self.contacts.items():
            data[name]=c.to_dict()
        with open(filename,"w",encoding="utf-8")as f :
            json.dump(data,f,ensure_ascii=False,indent=2)
        print(f"已保存 {len(self.contacts)} 位联系人")
    def load(self,filename="contacts.json"):
        try:
            with open(filename,"r",encoding="utf-8") as f:
                data=json.load(f)
        except FileNotFoundError:
            print("没有存档，按空通讯录启动")
            return
        self.contacts.clear()
        for name,d in data.items():
            self.contacts[name]=Contact(name=name,**d)
        print(f"已加载 {len(self.contacts)} 位联系人")
book = AddressBook()
book.add("张三", "13800000001", "测试联系人")
book.add("李四", "13800000002", "测试联系人")
book.save("book.json")
book2 = AddressBook()
book2.load("book.json")
book2.show_all()
c = book2.find("李四")
print(type(c))
print(c.phone)




