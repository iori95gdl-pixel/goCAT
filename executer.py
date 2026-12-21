def execute(tree):
    print("Step 4 of 4")
    print("Executing...")
    print("====OUTPUT====")

    variables = {}

    for node in tree:
        if node["type"] == "variable":
            variables[node["name"]] = node["value"]

        elif node["type"] == "print":
            if node["is_variable"]:
                nombre = node["value"]

                if nombre not in variables:
                    raise NameError(
                        f"The cat '{nombre}' doesnt exist "
                        f"(line {node['line']})"
                    )

                print(variables[nombre])
            else:
                print(node["value"])
