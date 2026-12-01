import argparse


# parse_input: It will get the raw input from the terminal, say the user ran `python3 sorting_cli.py --rename "ndy" "don"`.
def parse_input():
    parser = argparse.ArgumentParser(description="Sorting CLI")

    # Required arguments
    parser.add_argument("old", help="current substring to find and replace")
    parser.add_argument("new", help="substring to replace the old one with")

    # Optional flags
    parser.add_argument(
        "-d",
        "--directory",
        help="include directories",
        action="store_true",
    )
    parser.add_argument(
        "-r",
        "--recursive",
        help="include subfolders and files",
        action="store_true",
    )

    return parser.parse_args()
