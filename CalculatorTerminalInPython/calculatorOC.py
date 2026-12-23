import webbrowser
import platform
import shutil
import os
import time



zametka = "Тут будет ваша заметка"

def create_file():
    namef = input("Введите имя вашего файла(он сохраниться там же где находиться калькулятор): ")
    with open(namef, "w") as f:
        pass
    print("Файл создан!")



def find_file():
    name = input("Введите имя файла:").lower()
    found = False  
    print("\nРезультаты поиска:")
    for root,dirs,files in os.walk("/"):         
        for file in files:
            if name in file.lower():
                print("Файл найден в: ", os.path.join(root,file))
                found = True

    if found == False:
        print("Такого файла нету") 



def text_stats():
    text = input("Введите ваш текст: ")
    letters = len(text)
    words = len(text.split())

    print(f"Количество букв: {letters}")
    print(f"Количество слов: {words}")

def clear():
    system = platform.system()
    if system == "Windows":
        os.system("cls")
    elif system == "Linux":
        os.system("clear")


def notebook():
    global zametka
    vibor = input("\n1 - записать заметку,\n2 - посмотреть заметку:\n")
    if vibor == "1":
        zametka = input("Что вы хотите записать: ")
        print("Сохраненно,вы можете посмотреть вашу заметку")
    elif vibor == "2":
        print(zametka)


def convert():
    rub = float(input("Сколько у вас рублей?: "))
    kurs = 80
    dollar = rub / kurs
    print("В долларах это примерно: ",dollar)


def SF():
    pc_name = platform.node()
    os_type = platform.system()

def math():
    primer = input("Введите свой пример: ")
    print("Результат:",eval(primer))

def full_disk():
    system = platform.system()
    if system == "Windows":
        print("\nВсе диски: ")
        os.system("wmic logicaldisk get name")
    elif system == "Linux":
        print("\nВот все диски на вашей системе:")
        os.system("cat /etc/apt/sources.list")


def commands():
    print("\nрешить пример-math,\nоткрыть браузер-open browser,\nсоздать файл - create_file\nсколько букв и слов в тексте - text_stats,\nПоиск файла - file_find\nпоказать все диски - full disk, \nоткрыть терминал - terminal\nрубли в доллары-kurs,\nзаметка - notebook,\nпосмотреть диск - disk,\nОчистить терминал - clear,\nвыход-exit,\n(на данный момент только эти команды доступны)\n")

def browser():
    webbrowser.open("https://google.com")


def disk():
    total, used, free = shutil.disk_usage("/")

    total_gb = round(total / (1024 * 1024 * 1024))
    used_gb = round(used / (1024 * 1024 * 1024))
    free_gb = round(free / (1024 * 1024 * 1024))

    print(f"\nВсего памяти: {total_gb} ГБ")
    print(f"Использованно: {used_gb} ГБ")
    print(f"Свободно: {free_gb}ГБ")


def terminal():
    system = platform.system()

    if system == "Windows":
        os.system("start cmd")

    elif system == "Linux":
        os.system("x-terminal-emulator")



print(f"""
     _________________     {SF()}@calculatorOC

    |  _____________  |    ---------------------
    | | 3.141592654 | |    OS: CalcOS v0.5 (Based on Python)
    | |_____________| |    Shell: CalculatorX Terminal
    |  ___ ___ ___   _  |    Uptime: Inside Loop Always
    | | 7 | 8 | 9 | |+| |    CPU: Brain Power v1.0
    | |___|___|___| |_| |    Memory: 100% Free for Math
    | | 4 | 5 | 6 | |-| |    License: Free for Brothers
    | |___|___|___| |_| |    
    | | 1 | 2 | 3 | |x| |    
    | |___|___|___| |_| |    
    | | . | 0 | = | |/| |    
    | |___|___|___| |_| |    
    |_________________|    
    """)




while True:
    t = time.strftime("%H:%M")

    print(f"\n{t}")
    print("\nЭто калькуляторOC(V0.5),вы можете вводить разные команды")

    otfet = input("Что вы хотите сделать,(если незнаете то напишите commands): ")
    if otfet.lower() == "math":
        math()       
    elif otfet.lower() == "commands":
        commands()
    elif otfet.lower() == "file_find":
        find_file()
    elif otfet.lower() == "clear":
        clear()
    elif otfet.lower() == "open browser":
        browser()
    elif otfet.lower() == "text_stats":
        text_stats()
    elif otfet.lower() == "kurs":
        convert()
    elif otfet.lower() == "create_file":
        create_file()
    elif otfet.lower() == "notebook":
        notebook()
    elif otfet.lower() == "disk":
        disk()
    elif otfet.lower() == "terminal":
        terminal()
    elif otfet.lower() == "full disk":
        full_disk()
    elif otfet.lower() == "exit":
        break
    else:
        print("Неизвестная команда")


    




