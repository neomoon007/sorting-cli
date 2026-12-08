# Sorting CLI, initialize the program here.
from sorting_cli.cli import parse_input
from sorting_cli.services import get_items, get_matches, rename_batch

# - validate_input: It will validate the input from parse_input function, if it isn't a valid input, it will print a formatted error to the user and stop the program.
# - dispatch_commands: It will call the different renaming functions depending on the input from the user, it will identify the command and call the appropriate function for that.
# - build_rename_batch: It will create a lst of dictionaries that have the file or folder name as key and file or folder path as value.
# - rename_formatted_batch: It will get the formatted list from build_rename_batch and it will execute the rename process for the folder that the program is running. If running a batch command, the program will ask the user for confirmation before executing it.


def main():
    args = parse_input()

    items = get_items(
        directory=args.directory,
        recursive=args.recursive,
    )

    matches = get_matches(items=items, old=args.old)

    rename_batch(items=matches, old=args.old, new=args.new)


if __name__ == "__main__":
    main()
