from pathlib import Path
import re

# ==========================
# CHANGE THIS TO YOUR DESKTOP
# ==========================
BASE_PATH = Path(r"C:\Users\ka447\Desktop")


def create_structure(tree_text):
    lines = [line.rstrip() for line in tree_text.splitlines() if line.strip()]

    if not lines:
        print("No input received.")
        return

    stack = []
    folders = 0
    files = 0

    for i, line in enumerate(lines):

        # -------- Determine nesting level --------
        level = 0
        pos = 0

        while True:
            part = line[pos:pos + 4]

            if part == "│   " or part == "    ":
                level += 1
                pos += 4
            else:
                break

        # -------- Remove tree symbols --------
        name = re.sub(r'^[│ ]*(├── |└── )?', '', line).strip()

        if not name:
            continue

        is_folder = name.endswith("/")

        if is_folder:
            name = name[:-1]

        # -------- Root Folder --------
        if i == 0:
            root = BASE_PATH / name
            root.mkdir(parents=True, exist_ok=True)

            stack = [root]
            folders += 1

            print("📁", root)
            continue

        # -------- Go back to parent --------
        while len(stack) > level + 1:
            stack.pop()

        parent = stack[-1]

        # -------- Folder --------
        if is_folder:
            folder = parent / name
            folder.mkdir(parents=True, exist_ok=True)

            stack.append(folder)
            folders += 1

            print("📁", folder)

        # -------- File --------
        else:
            file = parent / name
            file.parent.mkdir(parents=True, exist_ok=True)

            file.touch(exist_ok=True)

            files += 1

            print("📄", file)

    print("\n============================")
    print("Completed Successfully")
    print(f"Folders : {folders}")
    print(f"Files   : {files}")
    print("============================")


# ==========================
# INPUT
# ==========================

print("Paste your folder tree.")
print("Press ENTER twice when finished.\n")

tree_lines = []

while True:
    line = input()

    if line == "":
        break

    tree_lines.append(line)

tree = "\n".join(tree_lines)

create_structure(tree)