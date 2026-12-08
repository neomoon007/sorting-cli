from pathlib import Path


def get_items(directory, recursive) -> list[Path]:
    if directory and recursive:
        items: list[Path] = [item for item in Path(".").rglob("*")]
        print(items)
    elif directory:
        items: list[Path] = [item for item in Path(".").iterdir()]
    elif recursive:
        items: list[Path] = [item for item in Path(".").rglob("*") if item.is_file()]
    else:
        items: list[Path] = [item for item in Path(".").iterdir() if item.is_file()]

    return items


def get_matches(items: list[Path], old) -> list[dict]:
    processed_items = []
    for item in items:
        if item.name.find(old) != -1:
            processed_items.append({"path": item, "index": item.name.find(old)})

    return processed_items


def rename_batch(items: list[dict], old, new):
    old_length = len(old)

    for item in items:
        item_path = item["path"]
        item_index = item["index"]

        old_name = item_path.name
        new_name = old_name[:item_index] + new + old_name[item_index + old_length :]

        item_path.rename(item_path.with_name(new_name))
