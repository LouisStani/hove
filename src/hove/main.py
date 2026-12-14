import sys

import questionary
from rich.console import Console

console = Console()

def main():
    try:
        console.print("[bold green]Hove[/green bold]")
        console.print("[white]Welcome to your homelab assistant[/white]")
        choice = questionary.select(
            "What do you want to do:",
            choices=[
                "Monitor",
                "Manage",
                "Reboot",
                "Exit"
            ],
            use_shortcuts=True
        ).ask()
        match choice:
            case "Monitor":
                health_check()
            case "Manage":
                manage()
            case "Reboot":
                reboot()
            case "Exit":
                sys.exit()
            case _:
                console.print("[red bolt]Unknown answer[/]")

    except KeyboardInterrupt:
        console.print("\n[red]Leaving and saving[/red]")

if __name__ == "__main__":
    main()
