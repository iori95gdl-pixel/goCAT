import re

VARIABLE = re.compile(
    r'^new\s+cat\s+([A-Za-z_]\w*)\s+"([^"]*)"\s*$'
)


PRINT = re.compile(
    r'^catsays:\s*(?:"([^"]*)"|([A-Za-z_]\w*))\s*$'
)


def validate(lines):
    tree = []
    print("Step 3 of 4")

    for line_number, original_line in enumerate(lines, start=1):
        line = original_line.strip()

       
        if not line or line.startswith("catfood:"):
            continue

        match = VARIABLE.fullmatch(line)
        if match:
            tree.append({
                "type": "variable",
                "name": match.group(1),
                "value": match.group(2),
                "line": line_number,
            })
            continue

        match = PRINT.fullmatch(line)
        if match:
            if match.group(1) is not None:
                
                tree.append({
                    "type": "print",
                    "value": match.group(1),
                    "is_variable": False,
                    "line": line_number,
                })
            else:
                
                tree.append({
                    "type": "print",
                    "value": match.group(2),
                    "is_variable": True,
                    "line": line_number,
                })
            continue

        raise SyntaxError(
            f"oh your cat says you give him the wrong food, "
            f"here: {line_number}: {original_line.rstrip()}"
        )

    return tree
