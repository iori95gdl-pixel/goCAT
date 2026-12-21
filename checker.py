def check(o):
    from Syntaxtree import validate
    from executer import execute
    from pathlib import Path
    from Syntaxtree import validate
    print("Step 2 of 4")
    print("checking the code...")

    folder = Path(__file__).parent / "insertyourfilecodehere"
    archivos = sorted(
        ruta for ruta in folder.iterdir()
        if ruta.is_file() and ruta.suffix.lower() == ".gct"
    )

    if not archivos:
        raise FileNotFoundError(f"No .gct file found in {folder}")

    archivo = archivos[0]
    print(f"Opening the file: {archivo.name}")

    with archivo.open("r", encoding="utf-8") as f:
        codigo = f.readlines()

    try:
        arbol = validate(codigo)
    except SyntaxError as error:
        print(error)
        return

    print("correct food! meoww!! (Syntax OK)")

    if o == "y":
        for linea in codigo:
            print(linea, end="")
    execute(arbol)
