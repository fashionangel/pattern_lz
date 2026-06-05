class Mobile:
    def __init__(self):
        self.memory = 0
        self.ram = 0
        self.screen = None
        self.cost = 0
        self.processor = 0

    def __str__(self): 
        return (f"Характеристики Смартфона: Память: {self.memory}, Оперативная память: {self.ram}, Тип экрана: {self.screen}, Цена: {self.cost}, Процессор: {self.processor}")
        
class MobileBuilder:
    def __init__(self):
        self.mobile = Mobile()

    def set_memory(self, memory: str):
        self.mobile.memory = memory
        return self
    
    def set_ram(self, ram: str):
        self.mobile.ram = ram
        return self
    
    def set_screen(self, screen: str):
        self.mobile.screen = screen
        return self
    
    def set_cost(self, cost: str):
        self.mobile.cost = cost
        return self
    
    def set_processor(self, processor: str):
        self.mobile.processor = processor
        return self
    
    def build(self):
        return self.mobile
    
def main():
    mobile = (
        MobileBuilder()
        .set_memory("256gb")
        .set_ram("12gb")
        .set_screen("AMOLED")
        .set_cost("1000$")
        .set_processor("Qualcomm Snapdragon 8 Elite")
        .build()  
    )
    print(mobile)

if __name__ == "__main__":
    main()  
    