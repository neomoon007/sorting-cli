# sorting-cli

Sorting CLI is my CSE111 final project. It aims to rename multiple files at once using pathlib to mimic the Refactor function in VS Code for renaming variables across the whole project.

The idea is that you run the the command like a mv command

```
poetry run sorting-cli old_filename_substring new_filename_substring -d -r
```

If the there are no files/folders that match the first argument then it prints this to the user

```
ERROR: No matches found for "search_term"!
```

If the user sends an empty value for the {old} argument, then this happens

```
ERROR: ERROR: "old" cannot be an empty name!
```

the default is going wildcard find the files that have the first argument as substring and then rename all of those files changing only the substring to the new substring.

the flags:
-r flag for recursive: all occurencies even in subfolders, not just the current folder.
-d flag for directory: it will also rename the directories, not just the files.
the project scope is going to be from where the command is ran from.

the default then when running the command without any flags is that it will only rename the files in the current folder.

## Get started

### Requirements

- Python 3.14 or more recent
- Poetry

### How to install it

```
# First you gotta clone the repo
git clone https://github.com/neomoon007/sorting-cli.git

# Then enter the directory
cd sorting-cli

# And finally install the dependencies
poetry install
```

### How to run it

```
# Run with the help flag to see the commands
poetry run sorting-cli -h

# Rename only files that are only in the directory that you are in right now
poetry run sorting-cli old_substring new_substring

# Rename both files and folders in the directory that you are in right now
poetry run sorting-cli old_substring new_substring -d

# Rename only files but for both this folder and also all sub folders as well
poetry run sorting-cli old_substring new_substring -r

# Rename both files and folder for both this directory and also all subdirectories (project wise renaming idea)
poetry run sorting-cli old_substring new_substring -d -r
```

### Test suite (pytest)

```
# Run pytest from the project main directory
poetry run pytest
```
