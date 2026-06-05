class Music:
    def __init__(self, title, artist, album):
        self.title = title
        self.artist = artist
        self.album = album

    def display(self):
        print(f'Трек: {self.title}, Исполнитель: {self.artist}, Альбом: {self.album}')


# Компоновщик
class Playlist:
    def __init__(self, name: str):
        self.name = name
        self.tracks = []  
    # Использую *items для передачи элементов через ,
    def add(self, *items):
        for item in items:
            self.tracks.append(item)

    def display(self):
        print(f"Плейлист: {self.name}")
        
        for item in self.tracks:
            item.display()
            
def main():
    t1 = Music("In the End", "Linkin Park", "Hybrid Theory")
    t2 = Music("Numb", "Linkin Park", "Meteora")
    t3 = Music("Спокойная ночь", "КИНО", "Группа Крови")
    t4 = Music("Umbrella", "Rihanna, Jay-Z", "Good Girl Gone Bad")
    t5 = Music("Stress", "Макс Корж", "Single")
    t6 = Music("Kрылья", "Nautilus Pompilius", "Крылья")
    t7 = Music("Ревность", "Каста", "Что нам делать в Греции")
    t8 = Music("Lose Yourself", "Eminem", "8 Mile: Music from and Inspired by the Motion Picture")
    t9 = Music("Space Bound", "Eminem", "Recovery")
    t10 = Music("Hailie’s Song", "Eminem", "The Eminem Show")

    rock_list = Playlist("Рок")
    rock_list.add(t1, t2)

    rep_list = Playlist("Реп")
    rep_list.add(t10, t9, t8, t7, t5)

    pop_list = Playlist("Поп")
    pop_list.add(t4)

    ru_list = Playlist("Русские песни")
    ru_list.add(t7, t6, t3)

    main_list = Playlist("Избранное")
    main_list.add(rock_list, rep_list, pop_list, ru_list)

    main_list.display()

if __name__ == "__main__":
    main()