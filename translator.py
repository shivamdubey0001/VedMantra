# translator.py - VedMantra Sanskrit Meaning & Usage Guide
# This module handles displaying mantra meanings in Hindi & English
# Plus shows when and why to use each mantra

import time
from rich.console import Console
from rich.panel import Panel
from rich.text import Text
from rich.align import Align
from mantra_db import get_mantra_data

console = Console()

def show_mantra_meaning(mantra_text):
    """
    Display the meaning of Sanskrit mantra in both Hindi and English
    Also shows usage context - when to chant, what benefits

    Args:
        mantra_text (str): The Sanskrit mantra entered by user

    Returns:
        bool: True if mantra found and displayed, False if not found
    """

    # Get mantra data from our database
    mantra_info = get_mantra_data(mantra_text)

    if not mantra_info:
        # If mantra not found in our database
        console.print("\n❌ [bold red]Sorry! This mantra is not in our database yet.[/bold red]")
        console.print("💡 [yellow]Tip: Check spelling or try a popular mantra like 'ॐ नमः शिवाय'[/yellow]")
        return False

    # Small delay for dramatic effect
    time.sleep(0.5)

    # Display the original mantra in a beautiful box
    mantra_display = Text(mantra_text, style="bold cyan", justify="center")
    mantra_panel = Panel(
        Align.center(mantra_display),
        title="🕉️ Sanskrit Mantra",
        border_style="cyan",
        padding=(1, 2)
    )
    console.print(mantra_panel)

    time.sleep(1)

    # Show Hindi meaning
    hindi_meaning = Text(mantra_info['hindi'], style="bold green")
    hindi_panel = Panel(
        Align.center(hindi_meaning),
        title="📜 Hindi Meaning (हिंदी अर्थ)",
        border_style="green",
        padding=(1, 2)
    )
    console.print(hindi_panel)

    time.sleep(1)

    # Show English meaning
    english_meaning = Text(mantra_info['english'], style="bold blue")
    english_panel = Panel(
        Align.center(english_meaning),
        title="📖 English Meaning",
        border_style="blue",
        padding=(1, 2)
    )
    console.print(english_panel)

    time.sleep(1)

    # Show usage context - when to use this mantra
    display_usage_context(mantra_info['usage'], mantra_info.get('benefits', ''))

    return True

def display_usage_context(usage_info, benefits=""):
    """
    Shows when and why to use this mantra

    Args:
        usage_info (str): When to use this mantra
        benefits (str): What benefits you get from chanting
    """

    # Create usage text with emoji and styling
    usage_text = Text()
    usage_text.append("🕐 When to Chant: ", style="bold yellow")
    usage_text.append(usage_info, style="white")

    if benefits:
        usage_text.append("\n\n🌟 Benefits: ", style="bold magenta")
        usage_text.append(benefits, style="white")

    # Display in a nice panel
    usage_panel = Panel(
        usage_text,
        title="📅 Usage Guide & Benefits",
        border_style="yellow",
        padding=(1, 2)
    )
    console.print(usage_panel)

def show_daily_suggestion():
    """
    Shows a random mantra suggestion for daily practice
    This makes the app more engaging and educational
    """

    from mantra_db import get_random_mantra

    console.print("\n💡 [bold cyan]Daily Mantra Suggestion:[/bold cyan]")

    suggestion = get_random_mantra()
    if suggestion:
        console.print(f"✨ Try chanting: [bold green]{suggestion['mantra']}[/bold green]")
        console.print(f"🎯 Purpose: [yellow]{suggestion['usage']}[/yellow]")
    else:
        console.print("🙏 Keep exploring the power of Sanskrit mantras!")

def show_pronunciation_help(mantra_text):
    """
    Shows pronunciation tips for Sanskrit mantras
    Helps users chant correctly for better spiritual benefits

    Args:
        mantra_text (str): The Sanskrit mantra
    """

    console.print("\n🗣️ [bold cyan]Pronunciation Tips:[/bold cyan]")

    # Basic Sanskrit pronunciation rules
    tips = [
        "• Pronounce each syllable clearly and slowly",
        "• 'ॐ' (Om) should be pronounced as 'A-U-M' with long vibration",
        "• Sanskrit 'a' sounds like 'u' in 'but'",
        "• Maintain steady breath while chanting",
        "• Focus on the meaning while reciting"
    ]

    for tip in tips:
        console.print(f"  {tip}", style="dim white")
        time.sleep(0.3)

def show_mantra_count_suggestion():
    """
    Suggests how many times to chant for different purposes
    Makes the spiritual practice more structured
    """

    console.print("\n🔢 [bold cyan]Chanting Count Suggestions:[/bold cyan]")

    counts = [
        "• For daily peace: 11 times",
        "• For meditation: 27 times", 
        "• For spiritual growth: 108 times",
        "• For quick blessing: 3 times"
    ]

    for count in counts:
        console.print(f"  {count}", style="dim yellow")
        time.sleep(0.3)

def handle_translation_error():
    """
    Handles cases where translation fails or mantra not recognized
    Provides helpful alternatives to user
    """

    console.print("\n🤔 [bold red]Mantra not recognized?[/bold red]")
    console.print("\n💭 [cyan]Here are some tips:[/cyan]")

    error_tips = [
        "✅ Check if you typed the mantra correctly",
        "✅ Try popular mantras like 'ॐ गं गणपतये नमः'",
        "✅ Make sure you're using Devanagari script",
        "✅ We're constantly adding new mantras to our database"
    ]

    for tip in error_tips:
        console.print(f"  {tip}", style="dim white")
        time.sleep(0.4)

def show_spiritual_context(mantra_category="general"):
    """
    Shows broader spiritual context about mantra chanting
    Educates users about the deeper meaning of their practice

    Args:
        mantra_category (str): Type of mantra (devotional, peace, etc.)
    """

    console.print(f"\n🧘‍♂️ [bold cyan]Spiritual Context:[/bold cyan]")

    context_info = {
        "devotional": "Devotional mantras connect you with divine energy and cultivate bhakti (devotion)",
        "peace": "Peace mantras calm the mind and create harmony within your consciousness", 
        "protection": "Protection mantras create a spiritual shield around you",
        "general": "Mantras are sacred sounds that align your vibration with cosmic frequencies"
    }

    info = context_info.get(mantra_category, context_info["general"])
    console.print(f"🌟 {info}", style="dim cyan")

# Helper function to clean and prepare mantra text
def clean_mantra_input(user_input):
    """
    Cleans user input to match our database format
    Handles common typing mistakes and variations

    Args:
        user_input (str): Raw input from user

    Returns:
        str: Cleaned mantra text
    """

    if not user_input:
        return ""

    # Remove extra spaces and normalize
    cleaned = user_input.strip()

    # Remove common punctuation that users might add
    cleaned = cleaned.replace(".", "").replace(",", "")

    # Handle common Om variations
    if cleaned.lower().startswith("om "):
        cleaned = "ॐ " + cleaned[3:]

    return cleaned

# Main function for testing this module
if __name__ == "__main__":
    # Test the translator with a sample mantra
    test_mantra = "ॐ नमः शिवाय"

    console.print("🧪 [bold yellow]Testing VedMantra Translator...[/bold yellow]")

    success = show_mantra_meaning(test_mantra)

    if success:
        show_pronunciation_help(test_mantra)
        show_mantra_count_suggestion()
        show_daily_suggestion()
    else:
        handle_translation_error()

    console.print("\n✅ [bold green]Translator test completed![/bold green]")