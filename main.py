#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
🪔 VedMantra CLI - Sanskrit Voice & Meaning Guide
Main application entry point - The heart of our desi AI project
Author: Your Name
Purpose: Bridge ancient Sanskrit wisdom with modern AI technology
"""

import os
import sys
import time
from rich.console import Console
from rich.panel import Panel
from rich.text import Text
from rich.align import Align

# Import our custom modules
try:
    from mantra_db import get_mantra_data, get_random_mantra
    from speak import speak_mantra
    from translator import show_mantra_meaning
    from utils import clear_screen, typewriter_effect, validate_sanskrit_input, show_welcome_banner
except ImportError as e:
    print(f"❌ Error importing modules: {e}")
    print("Please make sure all required files are in the same directory")
    sys.exit(1)

# Initialize rich console for beautiful CLI output
console = Console()

class VedMantraApp:
    """
    Main application class that handles the entire user journey
    From input to voice output to meaning display
    """

    def __init__(self):
        self.console = Console()
        self.session_count = 0  # Track how many mantras user has tried

    def welcome_user(self):
        """
        Show beautiful welcome screen with app info
        Makes user feel connected to the spiritual journey
        """
        clear_screen()

        # Create beautiful banner
        welcome_text = Text()
        welcome_text.append("🪔 ", style="bold yellow")
        welcome_text.append("VedMantra CLI", style="bold cyan")
        welcome_text.append(" – Sanskrit Voice & Meaning Guide ", style="bold white")
        welcome_text.append("🙏", style="bold yellow")

        subtitle = Text()
        subtitle.append("✨ ", style="bold magenta")
        subtitle.append("AI meets Ancient Wisdom - Explore Sanskrit with Voice & Meaning", style="italic bright_blue")
        subtitle.append(" ✨", style="bold magenta")

        # Show welcome panel
        welcome_panel = Panel(
            Align.center(welcome_text),
            subtitle=Align.center(subtitle),
            border_style="bright_cyan",
            padding=(1, 2)
        )

        self.console.print(welcome_panel)

        # Show app features
        features = Text()
        features.append("\n🎯 What can you do here?\n", style="bold bright_yellow")
        features.append("   • Enter any Sanskrit mantra\n", style="bright_green")
        features.append("   • Listen to perfect pronunciation\n", style="bright_green")
        features.append("   • Get Hindi & English meanings\n", style="bright_green")
        features.append("   • Learn when and how to use each mantra\n", style="bright_green")
        features.append("\n💡 Type 'help' for commands or 'random' for a surprise mantra!", style="italic bright_blue")

        self.console.print(features)

        # Add a small delay for better user experience
        time.sleep(1.5)

    def get_user_input(self):
        """
        Get mantra input from user with proper validation
        Handles special commands and ensures clean input
        """
        try:
            # Beautiful input prompt
            self.console.print("\n" + "="*50, style="dim")
            user_input = input("🔸 Please enter Sanskrit mantra (or 'help'/'exit'): ").strip()

            # Clean the input to remove extra spaces and normalize
            cleaned_input = user_input.strip()

            if not cleaned_input:
                self.console.print("❌ Please enter a valid mantra", style="bold red")
                return None

            return cleaned_input

        except KeyboardInterrupt:
            self.console.print("\n\n👋 Namaste! Thanks for using VedMantra", style="bold cyan")
            sys.exit(0)
        except Exception as e:
            self.console.print(f"❌ Input error: {str(e)}", style="bold red")
            return None

    def handle_special_commands(self, user_input):
        """
        Handle special commands like help, exit, random etc.
        Makes the app more interactive and user-friendly
        """
        command = user_input.lower().strip()

        if command in ['exit', 'quit', 'bye']:
            self.show_goodbye()
            return True

        elif command in ['help', 'h']:
            self.show_help()
            return True

        elif command in ['random', 'surprise']:
            random_mantra = get_random_mantra()
            if random_mantra:
                self.console.print(f"\n🎲 Random mantra for you: {random_mantra}", style="bold magenta")
                self.process_mantra(random_mantra)
            return True

        elif command in ['stats', 'count']:
            self.console.print(f"\n📊 You've explored {self.session_count} mantras in this session!", style="bold blue")
            return True

        return False

    def show_help(self):
        """
        Display helpful commands and usage information
        """
        help_text = Text()
        help_text.append("\n🆘 VedMantra Help & Commands\n", style="bold bright_yellow")
        help_text.append("━" * 40 + "\n", style="dim")
        help_text.append("📝 Commands:\n", style="bold cyan")
        help_text.append("   • Just type any Sanskrit mantra\n", style="bright_white")
        help_text.append("   • 'random' - Get a surprise mantra\n", style="bright_white")
        help_text.append("   • 'help' - Show this help\n", style="bright_white")
        help_text.append("   • 'stats' - Show session statistics\n", style="bright_white")
        help_text.append("   • 'exit' - Quit the application\n", style="bright_white")
        help_text.append("\n💡 Examples:\n", style="bold cyan")
        help_text.append("   • ॐ नमः शिवाय\n", style="bright_green")
        help_text.append("   • ॐ गं गणपतये नमः\n", style="bright_green")
        help_text.append("   • गायत्री मंत्र\n", style="bright_green")

        self.console.print(help_text)

    def process_mantra(self, mantra):
        """
        Main processing function - handles the complete mantra journey
        Voice → Meaning → Usage information
        """
        try:
            self.session_count += 1

            # Show processing animation
            self.console.print("\n🔄 Processing your mantra...", style="bold yellow")
            time.sleep(0.8)

            # Step 1: Voice output
            self.console.print("\n🔊 Playing mantra pronunciation:", style="bold bright_blue")
            self.console.print(f"   🕉️  {mantra}", style="bold bright_yellow")

            # Speak the mantra (with error handling)
            try:
                speak_success = speak_mantra(mantra)
                if speak_success:
                    self.console.print("   ✅ Audio played successfully", style="bright_green")
                else:
                    self.console.print("   ⚠️  Audio unavailable (check internet/speakers)", style="yellow")
            except Exception as e:
                self.console.print(f"   ❌ Audio error: {str(e)}", style="red")

            # Small delay for better experience
            time.sleep(1)

            # Step 2: Get and display meaning & usage
            meaning_success = show_mantra_meaning(mantra)

            if not meaning_success:
                self.handle_unknown_mantra(mantra)

        except Exception as e:
            self.console.print(f"❌ Error processing mantra: {str(e)}", style="bold red")
            self.console.print("Please try again or contact support", style="dim")

    def display_mantra_info(self, mantra, data):
        """
        Display beautiful formatted information about the mantra
        Including meaning, usage, and additional context
        """
        # Create beautiful info panel
        info_text = Text()
        info_text.append(f"🕉️  {mantra}\n\n", style="bold bright_yellow")

        # Hindi meaning
        info_text.append("📜 अर्थ (हिंदी):\n", style="bold bright_cyan")
        info_text.append(f"   {data.get('hindi', 'अर्थ उपलब्ध नहीं')}\n\n", style="bright_white")

        # English meaning
        info_text.append("📜 Meaning (English):\n", style="bold bright_cyan")
        info_text.append(f"   {data.get('english', 'Meaning not available')}\n\n", style="bright_white")

        # Usage information
        info_text.append("📆 When & How to Use:\n", style="bold bright_magenta")
        info_text.append(f"   {data.get('usage', 'General spiritual practice')}\n", style="bright_green")

        # Display in beautiful panel
        info_panel = Panel(
            info_text,
            title="🪔 Mantra Information",
            title_align="left",
            border_style="bright_blue",
            padding=(1, 2)
        )

        self.console.print("\n")
        self.console.print(info_panel)

        # Show completion message
        self.console.print("\n✅ Complete! Your mantra journey is finished.", style="bold bright_green")

    def handle_unknown_mantra(self, mantra):
        """
        Handle case when mantra is not in our database
        Provide helpful suggestions and encourage contribution
        """
        self.console.print(f"\n🤔 Hmm, I don't have information about: {mantra}", style="bold yellow")
        self.console.print("\n💡 But don't worry! Here's what I can do:", style="bright_blue")

        # Still try to provide voice output
        try:
            self.console.print("🔊 Let me still try to pronounce it for you...", style="dim")
            speak_mantra(mantra)
        except:
            pass

        # Suggest alternatives
        self.console.print("\n🎯 Suggestions:", style="bold cyan")
        self.console.print("   • Try typing 'random' for a mantra from our database", style="bright_white")
        self.console.print("   • Check spelling - Sanskrit can be tricky!", style="bright_white")
        self.console.print("   • This mantra will be added to future versions", style="bright_white")

    def show_goodbye(self):
        """
        Beautiful goodbye message when user exits
        """
        goodbye_text = Text()
        goodbye_text.append("\n🙏 ", style="bold yellow")
        goodbye_text.append("Thank you for using VedMantra!", style="bold bright_cyan")
        goodbye_text.append(" 🪔\n", style="bold yellow")
        goodbye_text.append(f"You explored {self.session_count} mantras today.\n", style="bright_blue")
        goodbye_text.append("May the ancient wisdom bring peace to your life.\n", style="italic bright_green")
        goodbye_text.append("नमस्ते! 🙏", style="bold bright_yellow")

        goodbye_panel = Panel(
            Align.center(goodbye_text),
            border_style="bright_magenta",
            padding=(1, 2)
        )

        self.console.print(goodbye_panel)
        sys.exit(0)

    def run(self):
        """
        Main application loop - keeps the app running until user exits
        This is where the magic happens!
        """
        # Show welcome screen
        self.welcome_user()

        # Main application loop
        while True:
            try:
                # Get user input
                user_input = self.get_user_input()

                if user_input is None:
                    continue

                # Handle special commands first
                if self.handle_special_commands(user_input):
                    continue

                # Process the mantra
                self.process_mantra(user_input)

                # Ask if user wants to continue
                self.console.print("\n" + "─" * 50, style="dim")
                continue_choice = input("🔄 Try another mantra? (y/n/help): ").strip().lower()

                if continue_choice in ['n', 'no', 'exit', 'quit']:
                    self.show_goodbye()
                elif continue_choice in ['help', 'h']:
                    self.show_help()

            except KeyboardInterrupt:
                self.show_goodbye()
            except Exception as e:
                self.console.print(f"\n❌ Unexpected error: {str(e)}", style="bold red")
                self.console.print("Let's continue... 💪", style="bright_blue")
                time.sleep(1)


def main():
    """
    Application entry point - starts the VedMantra journey
    """
    try:
        # Create and run the app
        app = VedMantraApp()
        app.run()

    except Exception as e:
        console = Console()
        console.print(f"\n❌ Fatal error starting VedMantra: {str(e)}", style="bold red")
        console.print("Please check your installation and try again", style="dim")
        sys.exit(1)


# Run the app when script is executed directly
if __name__ == "__main__":
    main()