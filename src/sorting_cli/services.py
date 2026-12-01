from pathlib import Path


def run_app(old, new, directory, recursive):
    # - get_file_names: It will get the file names for the program to process the command.
    # - get_folder_names: It will get the folder names for the program to process the command.
    items: list
    if directory and recursive:
        items = [item for item in Path(".").rglob("*")]
    elif directory:
        items = [item for item in Path(".").iterdir()]
    elif recursive:
        items = [item for item in Path(".").rglob("*") if item.is_file()]
    else:
        items = [item for item in Path(".").iterdir() if item.is_file()]

    print([item.name for item in items])  # Delete this line later...

    # Loop through the items, for each item in the list, check if {old} is a substring in the file/folder name, if it is, store the old filename, manipulate it in python in a way that the {new} substring takes its place, then use the Path library to rename that file/folder accordingly.
    # Try to separate the program using the functions you said you were going to create in your program as much as possible.


def validate_input():
    """
    Checks that the "old" argument is substring of at least one file/folder.
    Checks that the "new" argument is a valid substring, doesnt start or end with a trailing space.
    """
    pass
