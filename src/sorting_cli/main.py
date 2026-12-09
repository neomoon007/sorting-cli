from sorting_cli.cli import parse_input
from sorting_cli.services import get_items, get_matches, rename_batch


def main():
    args = parse_input()

    items = get_items(
        directory=args.directory,
        recursive=args.recursive,
    )

    matches = get_matches(items=items, old=args.old)
    if not matches:
        return

    rename_batch(items=matches, old=args.old, new=args.new)


if __name__ == "__main__":
    main()
