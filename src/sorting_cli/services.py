from pathlib import Path


def get_items(directory, recursive) -> list[Path]:
    if directory and recursive:
        items: list[Path] = [item for item in Path(".").rglob("*")]
        items.reverse()
    elif directory:
        items: list[Path] = [item for item in Path(".").iterdir()]
        items.reverse()
    elif recursive:
        items: list[Path] = [item for item in Path(".").rglob("*") if item.is_file()]
        items.reverse()
    else:
        items: list[Path] = [item for item in Path(".").iterdir() if item.is_file()]
        items.reverse()

    return items


def get_matches(items: list[Path], old) -> list[dict]:
    if not old:
        print('ERROR: "old" cannot be an empty name!')
        return []

    processed_items = []
    for item in items:
        if item.name.find(old) != -1:
            processed_items.append({"path": item, "index": item.name.find(old)})

    if not processed_items:
        print(f'ERROR: No matches found for "{old}"!')
        return []

    return processed_items


def rename_batch(items: list[dict], old, new):
    old_length = len(old)

    for item in items:
        item_path = item["path"]
        item_index = item["index"]

        old_name = item_path.name
        new_name = old_name[:item_index] + new + old_name[item_index + old_length :]

        if new_name:
            item_path.rename(item_path.with_name(new_name))
        else:
            print(f'ERROR: "{old_name}" cannot be renamed to an empty name!')
