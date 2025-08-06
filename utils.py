# utils.py - VedMantra Helper Functions & Utilities
# This module contains all the helper functions that make the app smooth
# Things like screen clearing, text effects, input validation etc.

import os
import sys
import time
import re
from rich.console import Console
from rich.text import Text
from rich.panel import Panel
from rich.align import Align
from rich.progress import Progress, SpinnerColumn, TextColumn

console = Console()

def clear_screen():
    """
    Clears the terminal screen for better user experience
    Works on both Windows and Unix-like systems
    """

    # Check which operating system we're on
    if os.name == 'nt':  # Windows
        os.system('cls')
    else:  # Mac, Linux, Unix
        os.system('clear')

def show_welcome_banner():
    """
    Displays a beautiful welcome banner when app starts
    Makes first impression memorable and spiritual
    """

    welcome_text = Text()
    welcome_text.append("🪔 ", style="bold yellow")
    welcome_text.append("VedMantra CLI", style="bold cyan")
    welcome_text.append(" 🪔", style="bold yellow")
    welcome_text.append("\n\n", style="")
    welcome_text.append("🕉️ Sanskrit Voice & Meaning Guide 🕉️", style="bold magenta")
    welcome_text.append("\n\n", style="")
    welcome_text.append("\"जहाँ AI मिलती है ancient wisdom से\"", style="italic dim cyan")
    welcome_text.append("\n", style="")
    welcome_text.append("\"Where AI meets Ancient Wisdom\"", style="italic dim blue")

    # Create beautiful panel around welcome text
    welcome_panel = Panel(
        Align.center(welcome_text),
        border_style="bright_yellow",
        padding=(2, 4),
        title="🙏 Namaste 🙏",
        subtitle="Ready for spiritual journey?"
    )

    console.print(welcome_panel)
    time.sleep(2)  # Give user time to read

def typewriter_effect(text, delay=0.03, style="white"):
    """
    Creates typewriter effect for text - types letter by letter
    Makes the output more engaging and human-like

    Args:
        text (str): Text to display with typewriter effect
        delay (float): Delay between each character
        style (str): Rich style for the text
    """

    for char in text:
        console.print(char, style=style, end='')
        time.sleep(delay)
    console.print()  # New line at end

def get_user_input(prompt_text="➡️ Enter your choice: ", input_type="string"):
    """
    Gets input from user with proper validation
    Handles different types of input and errors gracefully

    Args:
        prompt_text (str): What to show to user
        input_type (str): Type of input expected (string, number, yes_no)

    Returns:
        str/int/bool: User input in correct format
    """

    while True:
        try:
            # Show prompt with nice styling
            console.print(prompt_text, style="bold cyan", end='')
            user_input = input().strip()

            # Handle different input types
            if input_type == "string":
                if user_input:
                    return user_input
                else:
                    console.print("⚠️ Please enter something!", style="yellow")
                    continue

            elif input_type == "yes_no":
                if user_input.lower() in ['y', 'yes', 'हाँ', 'हां']:
                    return True
                elif user_input.lower() in ['n', 'no', 'नहीं', 'ना']:
                    return False
                else:
                    console.print("⚠️ Please enter y/n or yes/no", style="yellow")
                    continue

            elif input_type == "number":
                return int(user_input)

        except ValueError:
            console.print("⚠️ Please enter a valid number!", style="yellow")
            continue
        except KeyboardInterrupt:
            console.print("\n\n👋 Bye! Come back for more mantras!", style="bold yellow")
            sys.exit(0)
        except Exception as e:
            console.print(f"❌ Something went wrong: {str(e)}", style="red")
            continue

def validate_sanskrit_input(mantra_text):
    """
    Validates if the input looks like a Sanskrit mantra
    Checks for Devanagari script and common patterns

    Args:
        mantra_text (str): User input to validate

    Returns:
        dict: Validation result with success status and cleaned text
    """

    if not mantra_text:
        return {"success": False, "error": "Please enter a mantra", "cleaned": ""}

    # Remove extra spaces and normalize
    cleaned = mantra_text.strip()

    # Check if it has Devanagari characters
    devanagari_pattern = r'[\u0900-\u097F]'
    has_sanskrit = bool(re.search(devanagari_pattern, cleaned))

    if not has_sanskrit:
        return {
            "success": False, 
            "error": "Please use Sanskrit (Devanagari) script like 'ॐ नमः शिवाय'",
            "cleaned": cleaned
        }

    # Clean common mistakes
    cleaned = clean_common_mistakes(cleaned)

    return {"success": True, "error": None, "cleaned": cleaned}

def clean_common_mistakes(text):
    """
    Fixes common typing mistakes in Sanskrit mantras

    Args:
        text (str): Original mantra text

    Returns:
        str: Cleaned mantra text
    """

    # Remove unwanted punctuation
    text = re.sub(r'[।॥\.\,\!\?\;]', '', text)

    # Fix multiple spaces
    text = re.sub(r'\s+', ' ', text)

    # Common Om variations
    text = text.replace('ओम्', 'ॐ')
    text = text.replace('ओं', 'ॐ')

    # Fix common word spacing issues
    text = text.replace('नम:', 'नमः')
    text = text.replace('नम :', 'नमः')

    return text.strip()

def show_loading_animation(message="Processing your mantra", duration=2):
    """
    Shows a beautiful loading animation while processing
    Makes waiting time feel shorter and more engaging

    Args:
        message (str): What to show during loading
        duration (int): How long to show animation (seconds)
    """

    with Progress(
        SpinnerColumn(),
        TextColumn("[progress.description]{task.description}"),
        console=console,
        transient=True
    ) as progress:
        task = progress.add_task(f"🔄 {message}...", total=None)

        # Keep spinning for specified duration
        end_time = time.time() + duration
        while time.time() < end_time:
            time.sleep(0.1)
            progress.update(task)

def show_error_message(error_text, suggestion=""):
    """
    Shows error messages in a user-friendly way

    Args:
        error_text (str): The error that occurred
        suggestion (str): Helpful suggestion for user
    """

    error_display = Text()
    error_display.append("❌ ", style="bold red")
    error_display.append(error_text, style="red")

    if suggestion:
        error_display.append("\n\n💡 ", style="yellow")
        error_display.append(suggestion, style="yellow")

    error_panel = Panel(
        error_display,
        title="Oops! Something went wrong",
        border_style="red",
        padding=(1, 2)
    )

    console.print(error_panel)

def show_success_message(success_text):
    """
    Shows success messages with celebration

    Args:
        success_text (str): Success message to display
    """

    success_display = Text()
    success_display.append("✅ ", style="bold green")
    success_display.append(success_text, style="green")

    success_panel = Panel(
        Align.center(success_display),
        border_style="green",
        padding=(1, 2)
    )

    console.print(success_panel)

def create_separator(char="─", length=50, style="dim cyan"):
    """
    Creates decorative separator lines for better visual organization

    Args:
        char (str): Character to use for line
        length (int): Length of the line
        style (str): Rich style for the line
    """

    separator = char * length
    console.print(separator, style=style)

def show_exit_message():
    """
    Shows a beautiful goodbye message when user exits
    Leaves them with positive spiritual energy
    """

    exit_messages = [
        "🙏 धन्यवाद! आपका दिन शुभ हो!",
        "✨ May your mantras bring you peace and joy!",
        "🕉️ Keep chanting, keep growing spiritually!",
        "🌟 See you again for more divine wisdom!"
    ]

    # Pick a random message
    import random
    message = random.choice(exit_messages)

    exit_text = Text(message, style="bold cyan", justify="center")
    exit_panel = Panel(
        Align.center(exit_text),
        title="👋 Until we meet again",
        border_style="bright_cyan",
        padding=(1, 3)
    )

    console.print(exit_panel)

def pause_for_user(message="Press Enter to continue..."):
    """
    Pauses execution and waits for user to press Enter
    Gives user time to read information

    Args:
        message (str): What to show while waiting
    """

    console.print(f"\n💫 {message}", style="dim yellow")
    try:
        input()
    except KeyboardInterrupt:
        show_exit_message()
        sys.exit(0)

def format_mantra_for_display(mantra_text, max_width=40):
    """
    Formats mantra text for beautiful display
    Handles long mantras by breaking them nicely

    Args:
        mantra_text (str): The mantra to format
        max_width (int): Maximum width before line break

    Returns:
        str: Formatted mantra text
    """

    if len(mantra_text) <= max_width:
        return mantra_text

    # For long mantras, break at word boundaries
    words = mantra_text.split()
    lines = []
    current_line = ""

    for word in words:
        if len(current_line + " " + word) <= max_width:
            current_line += (" " if current_line else "") + word
        else:
            if current_line:
                lines.append(current_line)
            current_line = word

    if current_line:
        lines.append(current_line)

    return "\n".join(lines)

def get_terminal_width():
    """
    Gets current terminal width for responsive design
    Ensures our output looks good on all screen sizes

    Returns:
        int: Terminal width in characters
    """

    try:
        return os.get_terminal_size().columns
    except OSError:
        return 80  # Default fallback width

def center_text_in_terminal(text):
    """
    Centers text based on terminal width

    Args:
        text (str): Text to center

    Returns:
        str: Centered text with appropriate padding
    """

    terminal_width = get_terminal_width()
    text_width = len(text)

    if text_width >= terminal_width:
        return text

    padding = (terminal_width - text_width) // 2
    return " " * padding + text

def handle_ctrl_c():
    """
    Gracefully handles Ctrl+C interruption
    Shows nice exit message instead of ugly error
    """

    try:
        console.print("\n\n🛑 [yellow]Stopping VedMantra...[/yellow]")
        time.sleep(0.5)
        show_exit_message()
        sys.exit(0)
    except:
        sys.exit(0)

# Register the Ctrl+C handler
import signal
signal.signal(signal.SIGINT, lambda s, f: handle_ctrl_c())

# Main function for testing this module
if __name__ == "__main__":
    # Test all the utility functions

    console.print("🧪 [bold yellow]Testing VedMantra Utils...[/bold yellow]\n")

    # Test welcome banner
    show_welcome_banner()

    # Test typewriter effect
    typewriter_effect("🔤 Testing typewriter effect... looks cool!", style="cyan")

    # Test loading animation
    show_loading_animation("Testing loading animation", 2)

    # Test success message
    show_success_message("All utility functions working perfectly!")

    # Test separator
    create_separator("🌟", 30, "yellow")

    # Test Sanskrit validation
    test_mantra = "ॐ नमः शिवाय"
    validation = validate_sanskrit_input(test_mantra)
    console.print(f"✅ Sanskrit validation: {validation}")

    console.print("\n🎉 [bold green]All tests passed! Utils are ready![/bold green]")