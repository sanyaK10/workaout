num= str(input("Вфм прямокутник чи квадрат:"))
stte = str(input("введіть символ який бажаєте"))
match num:
    case "квадрат":
        srt = int(input("введіть довжину сторони"))
        for i in range(srt):
            for j in range(srt):
                print(stte,end = " ")
            print()
    case "прямокутник":
        srt1 = int(input("введіть довжину сторони 1"))
        srt2 = int(input("введіть довжину сторони 2"))
        for i in range(srt2):
            for j in range(srt1):
                print(stte,end = " ")
            print()
