import builder
import сomposite
import comand

def main():
    choose = int(input(' Первое задание: 0\n Второе задание: 1\n Третье задание: 2\n Выберите задание: '))
    match choose:
        case 0:
            builder.main()

        case 1:
            сomposite.main()

        case 2:
            comand.main()

        case _:
            print(f"Выберите число из данных")

if __name__ =='__main__':
    main()