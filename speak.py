#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
🔊 VedMantra Speech Engine - Advanced Sanskrit Voice System
Perfect pronunciation of Sanskrit mantras with multiple voice options
Author: Your Name
Purpose: Bring ancient mantras to life through AI-powered voice synthesis
"""

import os
import sys
import time
import tempfile
import threading
from pathlib import Path
from typing import Optional, Dict, List, Union, Callable

# Voice synthesis imports with fallback handling
try:
    from gtts import gTTS
    GTTS_AVAILABLE = True
except ImportError:
    GTTS_AVAILABLE = False
    print("⚠️  gTTS not available. Install with: pip install gtts")

try:
    import pyttsx3
    PYTTSX3_AVAILABLE = True
except ImportError:
    PYTTSX3_AVAILABLE = False
    print("⚠️  pyttsx3 not available. Install with: pip install pyttsx3")

try:
    import pygame
    PYGAME_AVAILABLE = True
except ImportError:
    try:
        import playsound
        PLAYSOUND_AVAILABLE = True
        PYGAME_AVAILABLE = False
    except ImportError:
        PLAYSOUND_AVAILABLE = False
        PYGAME_AVAILABLE = False
        print("⚠️  Audio playback not available. Install pygame or playsound")

class VoiceEngine:
    """
    Advanced voice engine for Sanskrit mantra pronunciation
    Supports multiple TTS engines with smart fallbacks
    """

    def __init__(self):
        self.voice_cache = {}  # Cache audio files for faster replay
        self.temp_dir = Path(tempfile.gettempdir()) / "vedmantra_audio"
        self.temp_dir.mkdir(exist_ok=True)

        # Voice settings
        self.default_language = 'hi'  # Hindi for better Sanskrit pronunciation
        self.speech_rate = 0.8  # Slower for clear pronunciation
        self.volume = 0.9

        # Initialize available engines
        self.engines = self._initialize_engines()
        self.current_engine = self._select_best_engine()

        print(f"🎵 Voice Engine initialized with: {self.current_engine}")

    def _initialize_engines(self) -> Dict[str, bool]:
        """
        Check which voice engines are available
        Returns dictionary of engine availability
        """
        engines = {
            'gtts_online': GTTS_AVAILABLE,
            'pyttsx3_offline': PYTTSX3_AVAILABLE,
            'system_fallback': True  # Always available as last resort
        }

        # Test pyttsx3 if available
        if PYTTSX3_AVAILABLE:
            try:
                test_engine = pyttsx3.init()
                test_engine.stop()
                engines['pyttsx3_offline'] = True
            except Exception:
                engines['pyttsx3_offline'] = False

        return engines

    def _select_best_engine(self) -> str:
        """
        Select the best available voice engine
        Preference: gTTS (online) > pyttsx3 (offline) > fallback
        """
        if self.engines.get('gtts_online'):
            return 'gtts_online'
        elif self.engines.get('pyttsx3_offline'):
            return 'pyttsx3_offline'
        else:
            return 'system_fallback'

    def _get_cache_path(self, text: str, language: str) -> Path:
        """
        Generate cache file path for audio
        Helps avoid re-generating same mantra audio
        """
        # Create hash-based filename for caching
        import hashlib
        text_hash = hashlib.md5(f"{text}_{language}".encode()).hexdigest()[:12]
        return self.temp_dir / f"mantra_{text_hash}.mp3"

    def _speak_with_gtts(self, text: str, language: str = 'hi') -> bool:
        """
        Use Google Text-to-Speech for high quality pronunciation
        Best for Sanskrit as it handles Devanagari well
        """
        try:
            # Check cache first
            cache_path = self._get_cache_path(text, language)

            if not cache_path.exists():
                # Generate new audio
                print("🎵 Generating pronunciation...")

                # Use Hindi for Sanskrit (better pronunciation)
                tts_lang = 'hi' if language in ['hi', 'sanskrit'] else language
                tts = gTTS(text=text, lang=tts_lang, slow=False)

                # Save to cache
                tts.save(str(cache_path))
                time.sleep(0.5)  # Allow file to be written

            # Play the audio
            return self._play_audio_file(cache_path)

        except Exception as e:
            print(f"❌ gTTS Error: {e}")
            return False

    def _speak_with_pyttsx3(self, text: str) -> bool:
        """
        Use offline pyttsx3 for basic pronunciation
        Fallback when internet is not available
        """
        try:
            engine = pyttsx3.init()

            # Configure voice settings
            voices = engine.getProperty('voices')

            # Try to find Hindi or Indian English voice
            for voice in voices:
                if any(lang in voice.name.lower() for lang in ['hindi', 'indian', 'india']):
                    engine.setProperty('voice', voice.id)
                    break

            # Set speech rate (slower for mantras)
            engine.setProperty('rate', int(200 * self.speech_rate))
            engine.setProperty('volume', self.volume)

            # Speak the text
            print("🔊 Playing with offline voice...")
            engine.say(text)
            engine.runAndWait()

            return True

        except Exception as e:
            print(f"❌ pyttsx3 Error: {e}")
            return False

    def _play_audio_file(self, file_path: Path) -> bool:
        """
        Play audio file using available audio library
        Tries pygame first, then playsound as fallback
        """
        try:
            if not file_path.exists():
                print(f"❌ Audio file not found: {file_path}")
                return False

            print("🔊 Playing mantra...")

            # Try pygame first (more reliable)
            if PYGAME_AVAILABLE:
                return self._play_with_pygame(file_path)
            elif PLAYSOUND_AVAILABLE:
                return self._play_with_playsound(file_path)
            else:
                # System fallback
                return self._play_with_system(file_path)

        except Exception as e:
            print(f"❌ Audio playback error: {e}")
            return False

    def _play_with_pygame(self, file_path: Path) -> bool:
        """Play audio using pygame mixer"""
        try:
            pygame.mixer.init()
            pygame.mixer.music.load(str(file_path))
            pygame.mixer.music.play()

            # Wait for playback to complete
            while pygame.mixer.music.get_busy():
                time.sleep(0.1)

            pygame.mixer.quit()
            return True

        except Exception as e:
            print(f"❌ Pygame error: {e}")
            return False

    def _play_with_playsound(self, file_path: Path) -> bool:
        """Play audio using playsound library"""
        try:
            from playsound import playsound
            playsound(str(file_path))
            return True

        except Exception as e:
            print(f"❌ Playsound error: {e}")
            return False

    def _play_with_system(self, file_path: Path) -> bool:
        """Play audio using system commands (last resort)"""
        try:
            import platform
            system = platform.system().lower()

            if system == 'windows':
                os.system(f'start "" "{file_path}"')
            elif system == 'darwin':  # macOS
                os.system(f'afplay "{file_path}"')
            elif system == 'linux':
                # Try common Linux audio players
                for player in ['mpg123', 'mpv', 'mplayer', 'aplay']:
                    if os.system(f'which {player} > /dev/null 2>&1') == 0:
                        os.system(f'{player} "{file_path}" > /dev/null 2>&1')
                        return True

            return True

        except Exception as e:
            print(f"❌ System audio error: {e}")
            return False

    def speak_mantra(self, mantra: str, language: str = 'hi', 
                    engine: Optional[str] = None) -> bool:
        """
        Main function to speak a Sanskrit mantra
        Auto-selects best available engine or uses specified one

        Args:
            mantra: Sanskrit mantra text
            language: Language code ('hi' for Hindi, 'en' for English)
            engine: Specific engine to use (optional)

        Returns:
            True if successful, False otherwise
        """
        try:
            if not mantra or not mantra.strip():
                print("❌ No mantra text provided")
                return False

            # Use specified engine or default
            selected_engine = engine if engine else self.current_engine

            print(f"🎵 Speaking mantra with {selected_engine}...")

            # Try primary engine
            success = False
            if selected_engine == 'gtts_online' and self.engines['gtts_online']:
                success = self._speak_with_gtts(mantra, language)
            elif selected_engine == 'pyttsx3_offline' and self.engines['pyttsx3_offline']:
                success = self._speak_with_pyttsx3(mantra)

            # Fallback to other engines if primary fails
            if not success:
                print("🔄 Trying fallback voice engine...")

                if selected_engine != 'gtts_online' and self.engines['gtts_online']:
                    success = self._speak_with_gtts(mantra, language)
                elif selected_engine != 'pyttsx3_offline' and self.engines['pyttsx3_offline']:
                    success = self._speak_with_pyttsx3(mantra)

            if success:
                print("✅ Mantra pronunciation completed")
                return True
            else:
                print("⚠️  Voice unavailable - showing text pronunciation guide")
                self._show_pronunciation_guide(mantra)
                return False

        except Exception as e:
            print(f"❌ Speech error: {e}")
            self._show_pronunciation_guide(mantra)
            return False

    def _show_pronunciation_guide(self, mantra: str):
        """
        Show text-based pronunciation guide when voice is unavailable
        Helps users learn correct pronunciation
        """
        try:
            print("\n📖 Pronunciation Guide:")
            print("─" * 40)
            print(f"🕉️  {mantra}")
            print("\n💡 Tips for Sanskrit pronunciation:")
            print("   • Each syllable should be pronounced clearly")
            print("   • 'ॐ' (Om) = AUM (A-U-M)")
            print("   • Vowels are pure: अ=a, इ=i, उ=u, ए=e, ओ=o")
            print("   • Chant slowly and with devotion")
            print("   • Focus on the meaning while chanting")

        except Exception as e:
            print(f"❌ Error showing pronunciation guide: {e}")

    def test_voice_engines(self) -> Dict[str, bool]:
        """
        Test all available voice engines
        Useful for diagnostics and setup verification
        """
        results = {}
        test_text = "ॐ नमः शिवाय"

        print("🧪 Testing voice engines...")

        # Test gTTS
        if self.engines['gtts_online']:
            try:
                print("Testing gTTS (online)...")
                results['gtts_online'] = self._speak_with_gtts(test_text, 'hi')
            except Exception:
                results['gtts_online'] = False

        # Test pyttsx3
        if self.engines['pyttsx3_offline']:
            try:
                print("Testing pyttsx3 (offline)...")
                results['pyttsx3_offline'] = self._speak_with_pyttsx3(test_text)
            except Exception:
                results['pyttsx3_offline'] = False

        return results

    def clear_cache(self) -> bool:
        """
        Clear audio cache to free up space
        Returns True if successful
        """
        try:
            import shutil
            if self.temp_dir.exists():
                shutil.rmtree(self.temp_dir)
                self.temp_dir.mkdir(exist_ok=True)
                print("🧹 Audio cache cleared successfully")
                return True
            return False
        except Exception as e:
            print(f"❌ Error clearing cache: {e}")
            return False

    def get_voice_info(self) -> Dict[str, Union[str, bool, int]]:
        """
        Get information about current voice settings
        """
        return {
            'current_engine': self.current_engine,
            'available_engines': self.engines,
            'language': self.default_language,
            'speech_rate': self.speech_rate,
            'volume': self.volume,
            'cache_dir': str(self.temp_dir),
            'gtts_available': GTTS_AVAILABLE,
            'pyttsx3_available': PYTTSX3_AVAILABLE,
            'audio_available': PYGAME_AVAILABLE or PLAYSOUND_AVAILABLE
        }

# Global voice engine instance
_voice_engine = None

def initialize_voice_engine() -> VoiceEngine:
    """
    Initialize global voice engine (singleton pattern)
    Returns the voice engine instance
    """
    global _voice_engine
    if _voice_engine is None:
        _voice_engine = VoiceEngine()
    return _voice_engine

def speak_mantra(mantra: str, language: str = 'hi', 
                engine: Optional[str] = None) -> bool:
    """
    Main function to speak a Sanskrit mantra
    This is the primary interface used by main.py

    Args:
        mantra: Sanskrit mantra text to speak
        language: Language code ('hi' for Hindi/Sanskrit, 'en' for English)
        engine: Specific voice engine to use (optional)

    Returns:
        True if speech was successful, False otherwise
    """
    try:
        voice_engine = initialize_voice_engine()
        return voice_engine.speak_mantra(mantra, language, engine)
    except Exception as e:
        print(f"❌ Failed to speak mantra: {e}")
        return False

def speak_mantra_async(mantra: str, language: str = 'hi',
                      callback: Optional[Callable[[bool], None]] = None) -> threading.Thread:
    """
    Speak mantra asynchronously (non-blocking)
    Useful for UI responsiveness

    Args:
        mantra: Sanskrit mantra text
        language: Language code
        callback: Optional callback function called with result

    Returns:
        Thread object for the speech task
    """
    def speak_task():
        try:
            result = speak_mantra(mantra, language)
            if callback:
                callback(result)
        except Exception as e:
            print(f"❌ Async speech error: {e}")
            if callback:
                callback(False)

    thread = threading.Thread(target=speak_task, daemon=True)
    thread.start()
    return thread

def test_voice_system() -> bool:
    """
    Test the complete voice system
    Returns True if at least one engine works
    """
    try:
        voice_engine = initialize_voice_engine()
        results = voice_engine.test_voice_engines()

        working_engines = [engine for engine, works in results.items() if works]

        if working_engines:
            print(f"✅ Voice system working! Available engines: {', '.join(working_engines)}")
            return True
        else:
            print("❌ No voice engines working. Check your installation.")
            return False

    except Exception as e:
        print(f"❌ Voice system test failed: {e}")
        return False

def get_voice_status() -> Dict[str, Union[str, bool, int]]:
    """
    Get current voice system status and capabilities
    Useful for troubleshooting and user information
    """
    try:
        voice_engine = initialize_voice_engine()
        return voice_engine.get_voice_info()
    except Exception as e:
        return {
            'error': str(e),
            'status': 'failed',
            'gtts_available': GTTS_AVAILABLE,
            'pyttsx3_available': PYTTSX3_AVAILABLE,
            'audio_available': PYGAME_AVAILABLE or PLAYSOUND_AVAILABLE
        }

def clear_voice_cache() -> bool:
    """
    Clear voice cache to free up disk space
    """
    try:
        voice_engine = initialize_voice_engine()
        return voice_engine.clear_cache()
    except Exception as e:
        print(f"❌ Error clearing voice cache: {e}")
        return False

# Quick utility functions
def speak_om() -> bool:
    """Quick function to speak Om"""
    return speak_mantra("ॐ")

def speak_gayatri() -> bool:
    """Quick function to speak Gayatri Mantra"""
    gayatri = "ॐ भूर्भुवः स्वः तत्सवितुर्वरेण्यं भर्गो देवस्य धीमहि धियो यो नः प्रचोदयात्"
    return speak_mantra(gayatri)

def speak_mahamrityunjaya() -> bool:
    """Quick function to speak Mahamrityunjaya Mantra"""
    maha = "ॐ त्र्यम्बकं यजामहे सुगन्धिं पुष्टिवर्धनम् उर्वारुकमिव बन्धनान्मृत्योर्मुक्षीय मामृतात्"
    return speak_mantra(maha)

# Auto-initialize on import
try:
    initialize_voice_engine()
    print("🎵 VedMantra Voice System ready!")
except Exception as e:
    print(f"⚠️  Voice system initialization warning: {e}")