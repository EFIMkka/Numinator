from rich import print

def user_input() -> int:
    user_num = None

    while user_num is None:
        try:
            user_num = int(input('Your number: '))

        except ValueError:
            print('[white on red]Number [b]must[/b] be valid integer! Please, try again:[/]')

    return user_num