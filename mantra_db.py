#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
🪔 VedMantra Database - Complete Sanskrit Mantra Collection
The treasure house of ancient wisdom - comprehensive mantra database
Author: Your Name
Purpose: Store mantras with meanings, pronunciations and spiritual context
"""

import random
import re
from typing import Dict, List, Optional, Union

class MantraDatabase:
    """
    Advanced mantra database class with search, categorization and filtering
    Designed to be easily expandable and maintainable
    """

    def __init__(self):
        self.mantras = self._load_mantras()
        self.categories = self._create_categories()
        self.search_index = self._build_search_index()

    def _load_mantras(self) -> Dict[str, Dict[str, str]]:
        """
        Complete collection of Sanskrit mantras with detailed information
        Each mantra has: hindi, english, usage, category, deity, benefits
        """
        return {
            # Universal & Cosmic Mantras
            "ॐ": {
                "hindi": "ब्रह्मांड की आदि ध्वनि, परमात्मा का प्रतीक",
                "english": "The primordial sound of the universe, symbol of the divine",
                "usage": "Daily meditation, start of any prayer, spiritual awakening",
                "category": "universal",
                "deity": "Brahman",
                "benefits": "Inner peace, spiritual connection, mental clarity",
                "pronunciation": "AUM (A-U-M)",
                "time": "Anytime, especially dawn and dusk"
            },

            "ॐ नमः शिवाय": {
                "hindi": "मैं शिव को नमस्कार करता हूँ - पंचाक्षर मंत्र",
                "english": "I bow to Lord Shiva - the five-syllable sacred formula",
                "usage": "Daily chanting, Shiva puja, meditation, spiritual purification",
                "category": "shiva",
                "deity": "Lord Shiva",
                "benefits": "Inner transformation, removal of negativity, spiritual growth",
                "pronunciation": "Om Na-mah Shi-va-ya",
                "time": "Monday, Mahashivaratri, morning and evening"
            },

            "ॐ गं गणपतये नमः": {
                "hindi": "मैं श्री गणेश को नमस्कार करता हूँ - विघ्न हर्ता",
                "english": "I bow to Lord Ganesha, the remover of obstacles",
                "usage": "Before starting new work, exams, business ventures, overcoming difficulties",
                "category": "ganesha",
                "deity": "Lord Ganesha",
                "benefits": "Remove obstacles, success in endeavors, wisdom, good fortune",
                "pronunciation": "Om Gam Ga-na-pa-ta-ye Na-mah",
                "time": "Wednesday, before any important work, morning"
            },

            # Gayatri & Solar Mantras
            "ॐ भूर्भुवः स्वः तत्सवितुर्वरेण्यं भर्गो देवस्य धीमहि धियो यो नः प्रचोदयात्": {
                "hindi": "गायत्री मंत्र - सबसे पवित्र मंत्र, सूर्य देव की स्तुति",
                "english": "Gayatri Mantra - Most sacred mantra, prayer to the solar deity for enlightenment",
                "usage": "Daily morning chanting, spiritual development, mental purification",
                "category": "gayatri",
                "deity": "Goddess Gayatri / Sun God",
                "benefits": "Wisdom, spiritual growth, mental clarity, protection",
                "pronunciation": "Om Bhur-Bhu-vah Svah Tat-sa-vi-tur-va-re-nyam Bhar-go De-va-sya Dhee-ma-hi Dhi-yo Yo Nah Pra-cho-da-yat",
                "time": "Sunrise, three times daily (morning, noon, evening)"
            },

            "ॐ सूर्याय नमः": {
                "hindi": "सूर्य देव को नमस्कार - सूर्य मंत्र",
                "english": "Salutation to the Sun God - Solar mantra",
                "usage": "Surya namaskara, morning prayers, health and vitality",
                "category": "surya",
                "deity": "Lord Surya",
                "benefits": "Health, vitality, positive energy, confidence",
                "pronunciation": "Om Sur-ya-ya Na-mah",
                "time": "Sunrise, Sunday, during sun salutations"
            },

            # Vishnu & Krishna Mantras
            "ॐ नमो भगवते वासुदेवाय": {
                "hindi": "वासुदेव (कृष्ण) को नमस्कार - द्वादशाक्षर मंत्र",
                "english": "Salutation to Lord Vasudeva (Krishna) - twelve-syllable mantra",
                "usage": "Krishna bhakti, daily worship, spiritual surrender",
                "category": "krishna",
                "deity": "Lord Krishna/Vishnu",
                "benefits": "Divine love, devotion, inner joy, spiritual protection",
                "pronunciation": "Om Na-mo Bha-ga-va-te Va-su-de-va-ya",
                "time": "Janmashtami, evening prayers, anytime for devotion"
            },

            "हरे कृष्ण हरे कृष्ण कृष्ण कृष्ण हरे हरे हरे राम हरे राम राम राम हरे हरे": {
                "hindi": "महामंत्र - हरे कृष्ण मंत्र, भक्ति का सर्वोच्च मंत्र",
                "english": "Maha Mantra - Hare Krishna chant, supreme devotional mantra",
                "usage": "Continuous chanting, kirtan, meditation, spiritual ecstasy",
                "category": "krishna",
                "deity": "Lord Krishna & Radha",
                "benefits": "Divine love, spiritual bliss, purification of consciousness",
                "pronunciation": "Ha-re Krish-na Ha-re Krish-na Krish-na Krish-na Ha-re Ha-re Ha-re Ra-ma Ha-re Ra-ma Ra-ma Ra-ma Ha-re Ha-re",
                "time": "Anytime, especially during kirtan and group chanting"
            },

            # Lakshmi & Prosperity Mantras
            "ॐ श्रीं महालक्ष्म्यै नमः": {
                "hindi": "महालक्ष्मी को नमस्कार - धन और समृद्धि के लिए",
                "english": "Salutation to Goddess Mahalakshmi for wealth and prosperity",
                "usage": "Friday prayers, business success, financial stability, Diwali",
                "category": "lakshmi",
                "deity": "Goddess Lakshmi",
                "benefits": "Wealth, prosperity, abundance, material success",
                "pronunciation": "Om Shreem Ma-ha-lak-shmi-yai Na-mah",
                "time": "Friday, Diwali, before business activities"
            },

            # Saraswati & Knowledge Mantras
            "ॐ ऐं सरस्वत्यै नमः": {
                "hindi": "सरस्वती माता को नमस्कार - ज्ञान और कला की देवी",
                "english": "Salutation to Goddess Saraswati for knowledge and arts",
                "usage": "Before studies, exams, learning new skills, artistic pursuits",
                "category": "saraswati",
                "deity": "Goddess Saraswati",
                "benefits": "Knowledge, wisdom, creativity, academic success",
                "pronunciation": "Om Aim Sa-ras-va-ti-yai Na-mah",
                "time": "Basant Panchami, before studies, Thursday"
            },

            # Hanuman & Strength Mantras
            "ॐ हं हनुमते नमः": {
                "hindi": "हनुमान जी को नमस्कार - शक्ति और साहस के लिए",
                "english": "Salutation to Lord Hanuman for strength and courage",
                "usage": "Tuesday prayers, overcoming fear, physical strength, protection",
                "category": "hanuman",
                "deity": "Lord Hanuman",
                "benefits": "Courage, strength, protection from evil, devotion",
                "pronunciation": "Om Ham Ha-nu-ma-te Na-mah",
                "time": "Tuesday, Saturday, when facing challenges"
            },

            # Durga & Protection Mantras
            "ॐ दुं दुर्गायै नमः": {
                "hindi": "दुर्गा माता को नमस्कार - शक्ति और सुरक्षा के लिए",
                "english": "Salutation to Goddess Durga for power and protection",
                "usage": "Navratri, protection from negativity, inner strength",
                "category": "durga",
                "deity": "Goddess Durga",
                "benefits": "Protection, inner strength, victory over evil",
                "pronunciation": "Om Dum Dur-ga-yai Na-mah",
                "time": "Navratri, Tuesday, when seeking protection"
            },

            # Healing & Peace Mantras
            "ॐ त्र्यम्बकं यजामहे सुगन्धिं पुष्टिवर्धनम् उर्वारुकमिव बन्धनान्मृत्योर्मुक्षीय मामृतात्": {
                "hindi": "महामृत्युंजय मंत्र - मृत्यु पर विजय, स्वास्थ्य और दीर्घायु",
                "english": "Mahamrityunjaya Mantra - Victory over death, health and longevity",
                "usage": "Health issues, healing, protection from accidents, spiritual liberation",
                "category": "healing",
                "deity": "Lord Shiva",
                "benefits": "Health, healing, protection from death, spiritual growth",
                "pronunciation": "Om Try-am-ba-kam Ya-ja-ma-he Su-gan-dhim Push-ti-var-dha-nam Ur-va-ru-ka-mi-va Ban-dha-nan Mri-tyor-muk-shi-ya Ma-mri-tat",
                "time": "When ill, Monday, during health challenges"
            },

            "ॐ शान्ति शान्ति शान्तिः": {
                "hindi": "शांति मंत्र - मन, शरीर और आत्मा की शांति के लिए",
                "english": "Peace mantra - for peace of mind, body and soul",
                "usage": "Meditation, stress relief, end of prayers, mental peace",
                "category": "peace",
                "deity": "Universal",
                "benefits": "Inner peace, stress relief, mental calmness",
                "pronunciation": "Om Shan-ti Shan-ti Shan-ti-hi",
                "time": "End of prayers, during stress, evening meditation"
            },

            # Guru & Wisdom Mantras
            "गुरुर्ब्रह्मा गुरुर्विष्णुः गुरुर्देवो महेश्वरः गुरुः साक्षात् परब्रह्म तस्मै श्री गुरवे नमः": {
                "hindi": "गुरु मंत्र - गुरु की महिमा, ज्ञान और मार्गदर्शन के लिए",
                "english": "Guru Mantra - Glory of the teacher, for knowledge and guidance",
                "usage": "Guru Purnima, before learning, respect to teachers",
                "category": "guru",
                "deity": "Guru/Teacher",
                "benefits": "Wisdom, right guidance, respect for knowledge",
                "pronunciation": "Gu-rur-brah-ma Gu-rur-vish-nu Gu-rur-de-vo Ma-hesh-va-ra Gu-ru Sak-shat Pa-ra-brah-ma Tas-mai Shri Gu-ra-ve Na-mah",
                "time": "Guru Purnima, Thursday, before studies"
            },

            # Success & Achievement Mantras
            "ॐ गणेशाय नमः": {
                "hindi": "गणेश जी को सरल नमस्कार - सफलता के लिए",
                "english": "Simple salutation to Lord Ganesha for success",
                "usage": "Quick prayer before any task, simple devotion",
                "category": "ganesha",
                "deity": "Lord Ganesha",
                "benefits": "Success, obstacle removal, good beginnings",
                "pronunciation": "Om Ga-ne-sha-ya Na-mah",
                "time": "Before any work, Wednesday"
            },

            # Family & Relationship Mantras
            "ॐ क्लीं कृष्णाय नमः": {
                "hindi": "कृष्ण जी को प्रेम और खुशी के लिए नमस्कार",
                "english": "Salutation to Lord Krishna for love and happiness",
                "usage": "Relationship harmony, joy, divine love",
                "category": "krishna",
                "deity": "Lord Krishna",
                "benefits": "Love, joy, relationship harmony, emotional healing",
                "pronunciation": "Om Kleem Krish-na-ya Na-mah",
                "time": "Evening, Janmashtami, when seeking love"
            }
        }

    def _create_categories(self) -> Dict[str, List[str]]:
        """
        Organize mantras by categories for easy browsing
        """
        categories = {}
        for mantra, data in self.mantras.items():
            category = data.get('category', 'general')
            if category not in categories:
                categories[category] = []
            categories[category].append(mantra)
        return categories

    def _build_search_index(self) -> Dict[str, List[str]]:
        """
        Build search index for faster mantra lookup
        Based on keywords, deities, and benefits
        """
        search_index = {}
        for mantra, data in self.mantras.items():
            # Index by deity
            deity = data.get('deity', '').lower()
            if deity and deity not in search_index:
                search_index[deity] = []
            if deity:
                search_index[deity].append(mantra)

            # Index by benefits keywords
            benefits = data.get('benefits', '').lower()
            benefit_words = benefits.split()
            for word in benefit_words:
                word = word.strip(',.')
                if len(word) > 3 and word not in search_index:
                    search_index[word] = []
                if len(word) > 3:
                    search_index[word].append(mantra)

        return search_index


# Global database instance
_mantra_db = MantraDatabase()

def get_mantra_data(mantra: str) -> Optional[Dict[str, str]]:
    """
    Get complete information about a specific mantra
    Returns None if mantra not found

    Args:
        mantra: Sanskrit mantra string

    Returns:
        Dictionary with hindi, english, usage, etc. or None
    """
    try:
        # Direct lookup first
        if mantra in _mantra_db.mantras:
            return _mantra_db.mantras[mantra]

        # Try fuzzy matching for common typos
        mantra_clean = mantra.strip()
        for stored_mantra in _mantra_db.mantras.keys():
            if _fuzzy_match(mantra_clean, stored_mantra):
                return _mantra_db.mantras[stored_mantra]

        return None

    except Exception as e:
        print(f"Error retrieving mantra data: {e}")
        return None

def get_random_mantra() -> Optional[str]:
    """
    Get a random mantra from the database
    Perfect for daily inspiration or discovery

    Returns:
        Random mantra string or None if error
    """
    try:
        mantras_list = list(_mantra_db.mantras.keys())
        if mantras_list:
            return random.choice(mantras_list)
        return None
    except Exception as e:
        print(f"Error getting random mantra: {e}")
        return None

def get_mantras_by_category(category: str) -> List[str]:
    """
    Get all mantras in a specific category

    Args:
        category: Category name (e.g., 'shiva', 'krishna', 'healing')

    Returns:
        List of mantras in that category
    """
    try:
        return _mantra_db.categories.get(category.lower(), [])
    except Exception as e:
        print(f"Error getting category mantras: {e}")
        return []

def search_mantras(query: str) -> List[str]:
    """
    Search mantras by keywords, deity, or benefits

    Args:
        query: Search term (deity name, benefit, etc.)

    Returns:
        List of matching mantras
    """
    try:
        query_lower = query.lower().strip()
        results = []

        # Search in index
        if query_lower in _mantra_db.search_index:
            results.extend(_mantra_db.search_index[query_lower])

        # Search in mantra text itself
        for mantra in _mantra_db.mantras.keys():
            if query_lower in mantra.lower():
                results.append(mantra)

        # Remove duplicates and return
        return list(set(results))

    except Exception as e:
        print(f"Error searching mantras: {e}")
        return []

def get_all_categories() -> List[str]:
    """
    Get list of all available categories

    Returns:
        List of category names
    """
    try:
        return list(_mantra_db.categories.keys())
    except Exception as e:
        print(f"Error getting categories: {e}")
        return []

def get_mantra_count() -> int:
    """
    Get total number of mantras in database

    Returns:
        Total mantra count
    """
    try:
        return len(_mantra_db.mantras)
    except Exception as e:
        print(f"Error getting mantra count: {e}")
        return 0

def get_daily_mantra() -> Optional[str]:
    """
    Get mantra of the day based on current day
    Different mantra for each day of week

    Returns:
        Daily recommended mantra or None
    """
    try:
        import datetime

        # Day-wise mantra recommendations
        daily_mantras = {
            0: "ॐ नमः शिवाय",  # Monday - Shiva
            1: "ॐ हं हनुमते नमः",  # Tuesday - Hanuman
            2: "ॐ गं गणपतये नमः",  # Wednesday - Ganesha
            3: "ॐ ऐं सरस्वत्यै नमः",  # Thursday - Saraswati
            4: "ॐ श्रीं महालक्ष्म्यै नमः",  # Friday - Lakshmi
            5: "ॐ हं हनुमते नमः",  # Saturday - Hanuman
            6: "ॐ सूर्याय नमः"  # Sunday - Surya
        }

        today = datetime.datetime.now().weekday()
        return daily_mantras.get(today, get_random_mantra())

    except Exception as e:
        print(f"Error getting daily mantra: {e}")
        return get_random_mantra()

def _fuzzy_match(input_mantra: str, stored_mantra: str, threshold: float = 0.8) -> bool:
    """
    Simple fuzzy matching for common typos and variations

    Args:
        input_mantra: User input mantra
        stored_mantra: Mantra in database
        threshold: Similarity threshold (0.0 to 1.0)

    Returns:
        True if mantras are similar enough
    """
    try:
        # Simple similarity check based on character overlap
        input_clean = re.sub(r'[^\w\s]', '', input_mantra.lower())
        stored_clean = re.sub(r'[^\w\s]', '', stored_mantra.lower())

        if not input_clean or not stored_clean:
            return False

        # Calculate simple similarity ratio
        common_chars = sum(1 for char in input_clean if char in stored_clean)
        max_len = max(len(input_clean), len(stored_clean))

        similarity = common_chars / max_len if max_len > 0 else 0
        return similarity >= threshold

    except Exception:
        return False

def add_mantra(mantra: str, hindi: str, english: str, usage: str, 
               category: str = "custom", deity: str = "", benefits: str = "") -> bool:
    """
    Add a new mantra to the database (runtime addition)

    Args:
        mantra: Sanskrit mantra text
        hindi: Hindi meaning
        english: English meaning
        usage: When and how to use
        category: Mantra category
        deity: Associated deity
        benefits: Benefits of chanting

    Returns:
        True if added successfully, False otherwise
    """
    try:
        mantra_data = {
            "hindi": hindi,
            "english": english,
            "usage": usage,
            "category": category.lower(),
            "deity": deity,
            "benefits": benefits
        }

        # Add to main database
        _mantra_db.mantras[mantra] = mantra_data

        # Update categories
        if category.lower() not in _mantra_db.categories:
            _mantra_db.categories[category.lower()] = []
        _mantra_db.categories[category.lower()].append(mantra)

        # Update search index
        if deity:
            if deity.lower() not in _mantra_db.search_index:
                _mantra_db.search_index[deity.lower()] = []
            _mantra_db.search_index[deity.lower()].append(mantra)

        return True

    except Exception as e:
        print(f"Error adding mantra: {e}")
        return False

# Quick access functions for common use cases
def get_peace_mantras() -> List[str]:
    """Get mantras for peace and stress relief"""
    return search_mantras("peace") + search_mantras("stress") + get_mantras_by_category("peace")

def get_prosperity_mantras() -> List[str]:
    """Get mantras for wealth and prosperity"""
    return search_mantras("wealth") + search_mantras("prosperity") + get_mantras_by_category("lakshmi")

def get_health_mantras() -> List[str]:
    """Get mantras for health and healing"""
    return search_mantras("health") + search_mantras("healing") + get_mantras_by_category("healing")

def get_wisdom_mantras() -> List[str]:
    """Get mantras for knowledge and wisdom"""
    return search_mantras("wisdom") + search_mantras("knowledge") + get_mantras_by_category("saraswati")

# For backward compatibility with main.py
def get_meaning_and_usage(mantra: str) -> Optional[Dict[str, str]]:
    """
    Alias for get_mantra_data for compatibility
    """
    return get_mantra_data(mantra)

# Database statistics for users
def get_database_stats() -> Dict[str, Union[int, List[str]]]:
    """
    Get comprehensive database statistics

    Returns:
        Dictionary with various statistics
    """
    return {
        "total_mantras": get_mantra_count(),
        "categories": get_all_categories(),
        "category_count": len(get_all_categories()),
        "popular_deities": ["Lord Shiva", "Lord Ganesha", "Lord Krishna", "Goddess Lakshmi", "Goddess Saraswati"],
        "database_version": "1.0"
    }
#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
📚 VedMantra Database - Sanskrit Mantra Repository
Contains mantras with meanings, pronunciations, and usage contexts
Author: Your Name  
Purpose: Store and manage Sanskrit mantras with complete information
"""

import random

# Main mantra database with complete information
MANTRAS_DB = {
    "ॐ": {
        "hindi": "ब्रह्म की आवाज, सर्वोच्च ध्वनि",
        "english": "The sound of Brahman, universal vibration",
        "usage": "Daily meditation, start of prayers, spiritual awakening",
        "category": "universal",
        "benefits": "Peace, focus, spiritual connection"
    },
    
    "ॐ नमः शिवाय": {
        "hindi": "मैं शिव को नमस्कार करता हूँ",
        "english": "I bow to Lord Shiva",
        "usage": "Daily chanting, Shiva worship, inner peace",
        "category": "devotional", 
        "benefits": "Peace, focus, spiritual strength, removal of negativity"
    },
    
    "ॐ गं गणपतये नमः": {
        "hindi": "मैं श्री गणेश को नमस्कार करता हूँ",
        "english": "I bow to Lord Ganesha",
        "usage": "Before starting new work, removing obstacles, success in endeavors",
        "category": "devotional",
        "benefits": "Obstacle removal, success, wisdom, new beginnings"
    },
    
    "ॐ सूर्याय नमः": {
        "hindi": "मैं सूर्य देव को नमस्कार करता हूँ", 
        "english": "I bow to the Sun God",
        "usage": "Morning prayers, Surya Namaskara, energy boost",
        "category": "solar",
        "benefits": "Energy, vitality, health, success"
    },
    
    "ॐ शांति शांति शांतिः": {
        "hindi": "शांति हो, शांति हो, शांति हो",
        "english": "Peace, peace, peace",
        "usage": "End of prayers, meditation, calming the mind",
        "category": "peace",
        "benefits": "Mental peace, stress relief, harmony"
    },
    
    "सर्वे भवन्तु सुखिनः": {
        "hindi": "सभी प्राणी सुखी हों",
        "english": "May all beings be happy",
        "usage": "Universal well-being prayers, compassion meditation",
        "category": "universal_welfare", 
        "benefits": "Compassion, positive karma, universal love"
    }
}

def get_mantra_data(mantra_text):
    """
    Get complete information about a mantra from database
    
    Args:
        mantra_text (str): The Sanskrit mantra to look up
        
    Returns:
        dict: Mantra information or None if not found
    """
    
    # Normalize input by removing extra spaces and common variations
    normalized = normalize_mantra_text(mantra_text)
    
    # Direct lookup first
    if normalized in MANTRAS_DB:
        return MANTRAS_DB[normalized]
    
    # Fuzzy matching for common variations
    for mantra_key in MANTRAS_DB.keys():
        if is_similar_mantra(normalized, mantra_key):
            return MANTRAS_DB[mantra_key]
    
    return None

def normalize_mantra_text(text):
    """
    Normalize mantra text for consistent lookup
    
    Args:
        text (str): Raw mantra text
        
    Returns:
        str: Normalized text
    """
    
    if not text:
        return ""
    
    # Remove extra whitespace and normalize
    normalized = text.strip()
    
    # Handle common Om variations
    normalized = normalized.replace("ओम्", "ॐ")
    normalized = normalized.replace("ओं", "ॐ") 
    
    # Remove punctuation
    normalized = normalized.replace("।", "").replace("॥", "")
    
    return normalized

def is_similar_mantra(input_mantra, db_mantra):
    """
    Check if two mantras are similar (for fuzzy matching)
    
    Args:
        input_mantra (str): User input mantra
        db_mantra (str): Database mantra
        
    Returns:
        bool: True if similar enough
    """
    
    # Simple similarity check - can be enhanced
    input_words = set(input_mantra.split())
    db_words = set(db_mantra.split())
    
    # If more than 60% words match, consider similar
    if len(input_words) == 0 or len(db_words) == 0:
        return False
        
    common_words = input_words.intersection(db_words)
    similarity_ratio = len(common_words) / max(len(input_words), len(db_words))
    
    return similarity_ratio >= 0.6

def get_random_mantra():
    """
    Get a random mantra from database for suggestions
    
    Returns:
        dict: Random mantra with key and data
    """
    
    if not MANTRAS_DB:
        return None
    
    random_key = random.choice(list(MANTRAS_DB.keys()))
    return {
        "mantra": random_key,
        "data": MANTRAS_DB[random_key],
        "hindi": MANTRAS_DB[random_key]["hindi"],
        "english": MANTRAS_DB[random_key]["english"],
        "usage": MANTRAS_DB[random_key]["usage"]
    }

def get_mantras_by_category(category):
    """
    Get all mantras of a specific category
    
    Args:
        category (str): Category to filter by
        
    Returns:
        dict: Mantras matching the category
    """
    
    filtered_mantras = {}
    for mantra, data in MANTRAS_DB.items():
        if data.get("category", "").lower() == category.lower():
            filtered_mantras[mantra] = data
    
    return filtered_mantras

def get_mantra_categories():
    """
    Get list of all available categories
    
    Returns:
        list: Available mantra categories
    """
    
    categories = set()
    for data in MANTRAS_DB.values():
        if data.get("category"):
            categories.add(data["category"])
    
    return sorted(list(categories))

def add_mantra_to_db(mantra, hindi_meaning, english_meaning, usage, category="general", benefits=""):
    """
    Add a new mantra to the database (for future expansion)
    
    Args:
        mantra (str): Sanskrit mantra text
        hindi_meaning (str): Hindi meaning
        english_meaning (str): English meaning  
        usage (str): When and how to use
        category (str): Mantra category
        benefits (str): Benefits of chanting
    """
    
    MANTRAS_DB[mantra] = {
        "hindi": hindi_meaning,
        "english": english_meaning,
        "usage": usage,
        "category": category,
        "benefits": benefits
    }

def get_total_mantras():
    """
    Get total number of mantras in database
    
    Returns:
        int: Total mantra count
    """
    
    return len(MANTRAS_DB)

# Testing function
def test_database():
    """
    Test the mantra database functionality
    """
    
    print("🧪 Testing VedMantra Database...")
    
    # Test direct lookup
    test_mantra = "ॐ नमः शिवाय"
    result = get_mantra_data(test_mantra)
    print(f"✅ Direct lookup: {result is not None}")
    
    # Test random mantra
    random_result = get_random_mantra()
    print(f"✅ Random mantra: {random_result is not None}")
    
    # Test categories
    categories = get_mantra_categories()
    print(f"✅ Categories found: {len(categories)}")
    
    # Test total count
    total = get_total_mantras()
    print(f"✅ Total mantras: {total}")
    
    print("🎉 Database test completed!")

# Run test if this file is executed directly
if __name__ == "__main__":
    test_database()
