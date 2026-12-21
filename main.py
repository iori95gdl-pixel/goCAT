def main():
    from checker import check
    import random
    from pathlib import Path


    print("Step 1 of 4")
    number = random.randint(1, 5)
    if number == 1:
        print("MeowMeow, my cats go on!")
    elif number == 2:
        print("calling the army of cats...")
    elif number == 3:
        print("meow")
    elif number == 4:
        print("go cat! go!")
    elif number == 5:
        print("meowsays: 'meow meowe  dont forget to take care of your petds'")
    option=input("do you want goCAT, to show all the code in the check process? y/n").strip().lower()
    if option == "y" or option == "n":
        check(option)
    else:
        print("Please just choose between y/n")
        exit()

if __name__ == "__main__":
    main()


#folder = Path(__file__).parent / "insertyourfilecodehere"


#archivorchivos = sorted(ruta for ruta in folder.iterdir() if ruta.is_file())

#if not archivos:
 #   raise FileNotFoundError(f"No hay archivos en {folder}")

#archivo = archivos[0]

#with archivo.open("r", encoding="utf-8") as f:
    #for numero_linea, linea in enumerate(f, start=1):
        #print(numero_linea, linea.rstrip("\n"))
