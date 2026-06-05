class Light:
    def turn_on(self):
        print("Свет включен")

class LightOnCommand:
    def __init__(self, light):
        self.light = light 

    def execute(self):
        self.light.turn_on()  

class RemoteControl:
    def press_button(self, command):
        command.execute()  #просто команда на выполнение

def main():
    lamp = Light()               
    button = LightOnCommand(lamp) 
    remote = RemoteControl() 

    remote.press_button(button)  
    
if __name__ == "__main__":
    main()