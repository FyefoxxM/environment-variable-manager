# Environment Variable Manager - TUI Demo

## Main Screen
```
┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓
┃ Environment Variable Manager                                            ┃
┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛

 Scanning /home/user/projects for .env files...

 Found 3 .env file(s):

 1. /home/user/projects/project-a/.env
    (5 variables)

 2. /home/user/projects/project-b/.env
    (5 variables)

 3. /home/user/projects/project-c/subdir/.env
    (3 variables)


 Press 1-9 to edit a file, or 'q' to quit

┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓
┃ q Quit                                                                  ┃
┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛
```

## Edit Screen (Press '1')
```
┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓
┃ Environment Variable Manager                                            ┃
┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛

  Editing: /home/user/projects/project-a/.env

             API_KEY: ┃abc123xyz                                          ┃

        DATABASE_URL: ┃postgresql://localhost/projecta                    ┃

               DEBUG: ┃True                                                ┃

                PORT: ┃3000                                                ┃

          SECRET_KEY: ┃my secret key with spaces                          ┃


  ╭──────────╮ ╭──────────────╮ ╭────────╮
  │   Save   │ │ Add Variable │ │ Cancel │
  ╰──────────╯ ╰──────────────╯ ╰────────╯

┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓
┃ escape Back  q Quit                                                     ┃
┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛
```

## Add Variable Screen
```
┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓
┃ Environment Variable Manager                                            ┃
┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛

  Add New Variable

  Variable Name:
  ┃MY_VAR                                                                 ┃

  Variable Value:
  ┃value                                                                  ┃

  ╭──────────╮ ╭────────╮
  │   Add    │ │ Cancel │
  ╰──────────╯ ╰────────╯

┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓
┃ escape Cancel  q Quit                                                   ┃
┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛
```

## Key Features Shown

✓ **Clean list view** - See all your .env files at a glance
✓ **Number selection** - Press 1-9 to edit any file
✓ **Live editing** - Change values directly in input fields
✓ **Add variables** - Easy interface to add new key-value pairs
✓ **Keyboard shortcuts** - ESC to go back, Q to quit
✓ **Variable count** - See how many variables each file has
✓ **Full paths** - Know exactly which project you're editing
