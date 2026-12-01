# sorting-cli
Sorting CLI is my CSE111 final project. It aims to rename multiple files at once using regex to mimic the Refactor function in VS Code for renaming variables across the whole project.

```
comd
```

The idea is that you run the the command like a mv command
```
python src/sorting_cli/main.py intro outro
```
if the there are no files/folders that match the first argument then it prints this to the user
```
sorting-cli: cannot stat 'first_argument': No such file or directory
```

the default is going wildcard find the files that have the first argument as substring and then rename all of those files changing only the substring to the new substring.

the flags:
-r flag for recursive: all occurencies even in subfolders, not just the current folder.
-d flag for directory: it will also rename the directories, not just the files.
the project scope is going to be from where the command is ran from.

the default then when running the command without any flags is that it will only rename the files in the current folder.

## Get started
```
poetry install
```

Run the program with the -h flag to list the available commands
```
poetry run sorting-cli -h
```