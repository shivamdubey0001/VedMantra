# 🪔 VedMantra CLI – Sanskrit Voice & Meaning Guide

A beautiful Python project where AI meets Indian culture! Learn Sanskrit mantras with voice pronunciation, meanings, and spiritual context.

## 📍 What is VedMantra?

VedMantra is your personal Sanskrit assistant that brings ancient wisdom to modern technology. It's a command-line app that helps you:

🔊 **Listen to mantras** - Hear correct Sanskrit pronunciation  
📖 **Understand meanings** - Get Hindi and English translations  
🕐 **Learn proper usage** - Know when and why to chant each mantra  
🙏 **Connect with culture** - Bridge the gap between tradition and technology  

Think of it as having a knowledgeable pandit ji in your computer who can teach you Sanskrit mantras anytime, anywhere!

## 🎤 How It Works

### Simple & Beautiful Flow:
```
🪔 Welcome to VedMantra – Your Sanskrit Voice Assistant

🙏 Please enter any Sanskrit mantra:
➡️ ॐ नमः शिवाय

🔊 Playing Mantra: 🕉️ ॐ नमः शिवाय...

📜 Meaning (Hindi): "मैं शिव को नमस्कार करता हूँ"
📜 Meaning (English): "I bow to Lord Shiva"
📆 Usage: Daily chanting for peace, focus, and inner strength

✅ Done. Do you want to try another mantra? (y/n)
```

It's that simple! Type any Sanskrit mantra, and VedMantra will:
1. **Speak it aloud** with proper pronunciation
2. **Explain the meaning** in both Hindi and English
3. **Tell you when to use it** - morning prayers, stress relief, specific occasions

## 🧠 Who Can Benefit?

### 👩‍🎓 **Students**
- Learn correct Sanskrit pronunciation
- Understand mantra meanings for cultural studies
- Practice for Sanskrit exams or cultural competitions

### 🧘‍♂️ **Spiritual Practitioners**
- Discover when and why to chant specific mantras
- Learn new mantras for different purposes
- Deepen understanding of spiritual practices

### 📱 **Developers**
- Use the backend logic in Sanskrit learning apps
- Explore AI + culture combinations
- Build upon this foundation for larger projects

### 🌍 **Culture Enthusiasts**
- Connect with Indian spiritual traditions
- Learn about ancient wisdom in a modern way
- Share cultural knowledge with others

## 🔧 Technology Stack

VedMantra uses simple but powerful technologies:

- **gTTS (Google Text-to-Speech)** - For beautiful Sanskrit pronunciation
- **JSON** - To store mantra database with meanings and usage
- **Rich** - For colorful and attractive CLI output
- **Time** - For smooth delays and natural flow
- **Python Standard Libraries** - For file handling and core functionality

### Optional Enhancements:
- **playsound** - Alternative audio playback
- **pyttsx3** - Offline voice synthesis option

## 📁 Project Structure Explained

Here's what each file does in our VedMantra family:

### 🎮 **main.py** - The Heart of the App
- Controls the entire user experience
- Handles user input and manages flow
- Coordinates between all other modules
- Makes everything work together smoothly

### 📜 **mantra_db.py** - The Knowledge Treasury
Contains our collection of mantras with complete information:

```python
mantras = {
    "ॐ नमः शिवाय": {
        "hindi": "मैं शिव को नमस्कार करता हूँ",
        "english": "I bow to Lord Shiva", 
        "usage": "Peace, focus, Shiva puja, daily chant"
    },
    "ॐ गं गणपतये नमः": {
        "hindi": "मैं श्री गणेश को नमस्कार करता हूँ",
        "english": "I bow to Lord Ganesha",
        "usage": "Before starting new work, remove obstacles"
    }
}
```

### 🔊 **speak.py** - The Voice Module
- Converts Sanskrit text to speech using gTTS
- Plays the audio so you can hear proper pronunciation
- Handles different voice synthesis options
- Makes mantras come alive with sound

### 🈳 **translator.py** - The Meaning Explainer
- Shows Hindi and English translations
- Provides context about when to use each mantra
- Explains the spiritual significance
- Bridges language barriers

### 🧰 **utils.py** - The Helper Toolkit
- Creates beautiful CLI output with emojis
- Provides smooth typing effects
- Cleans and validates user input
- Makes the app feel polished and professional

## 🌟 Key Features

### 🔊 **Perfect Pronunciation**
Never wonder how to pronounce Sanskrit mantras correctly. VedMantra speaks them with proper accent and rhythm.

### 🌐 **Bilingual Support**
Get meanings in both Hindi and English, making it accessible to speakers of either language.

### 📚 **Cultural Context**
Learn not just what mantras mean, but when, why, and how to use them in spiritual practice.

### 🎨 **Beautiful Interface**
Rich, colorful CLI with emojis and smooth animations makes learning enjoyable.

### 📱 **Offline Capable**
With pyttsx3 integration, can work without internet connection.

### 🔧 **Extensible Design**
Easy to add new mantras, meanings, and features to the database.

## 🚀 Getting Started

### Prerequisites:
- Python 3.7 or higher
- Internet connection (for gTTS)
- Speakers or headphones to hear the mantras
- Curiosity about Sanskrit and Indian culture!

### Installation Steps:
1. **Download the project** files to your computer
2. **Install required packages**: 
   ```bash
   pip install gtts rich playsound
   ```
3. **Navigate to project folder** in your terminal
4. **Run the app**: 
   ```bash
   python main.py
   ```
5. **Start learning Sanskrit mantras!**

## 💡 How to Use VedMantra

### 🎯 **Basic Usage:**
1. Type any Sanskrit mantra when prompted
2. Listen to the pronunciation
3. Read the meanings in Hindi and English
4. Learn when and why to use this mantra
5. Try another mantra or exit

### 🧠 **Pro Tips:**
- **Start with simple mantras** like "ॐ" or "ॐ नमः शिवाय"
- **Listen multiple times** to get pronunciation right
- **Practice daily** to build your Sanskrit vocabulary
- **Share with family** to spread cultural knowledge
- **Add your own mantras** to the database

## 📖 Sample Mantras You Can Try

### 🕉️ **Basic Mantras:**
- **ॐ** - The universal sound
- **ॐ नमः शिवाय** - Salutation to Lord Shiva
- **ॐ गं गणपतये नमः** - Prayer to Lord Ganesha

### 🌅 **Morning Mantras:**
- **ॐ सूर्याय नमः** - Sun salutation
- **गायत्री मंत्र** - For wisdom and knowledge

### 🙏 **Peace Mantras:**
- **ॐ शांति शांति शांतिः** - For universal peace
- **सर्वे भवन्तु सुखिनः** - May all beings be happy

## 🌈 Future Possibilities

VedMantra has enormous potential for expansion:

### 📱 **Mobile App Version**
- Touch-friendly interface for phones and tablets
- Voice recognition to check your pronunciation
- Daily mantra reminders and notifications

### 🎓 **Educational Features**
- Sanskrit learning courses integrated with mantras
- Quiz mode to test your knowledge
- Progress tracking for regular practice

### 🎵 **Enhanced Audio**
- Traditional music backgrounds for mantras
- Different voice options (male, female, different styles)
- Tempo controls for meditation purposes

### 🌍 **Cultural Expansion**
- Regional language support (Tamil, Telugu, Bengali, etc.)
- Festival-specific mantra collections
- Stories and legends behind each mantra

### 🤝 **Community Features**
- User-contributed mantra database
- Pronunciation feedback from native speakers
- Cultural discussions and Q&A sections

### 🔗 **Integration Capabilities**
- Connect with meditation apps
- Calendar integration for daily practices
- Smart home device compatibility

## 🛡️ Cultural Sensitivity

VedMantra is built with deep respect for Sanskrit and Hindu traditions:

- **Authentic Sources** - All mantras are researched from traditional texts
- **Respectful Presentation** - Cultural context is provided with care
- **Educational Purpose** - Designed to promote understanding, not appropriate culture
- **Open Learning** - Welcomes people of all backgrounds to learn about Sanskrit

## 👨‍💻 About the Creator

Created by **Shivam Dubey** with the vision of using technology to preserve and share India's rich spiritual heritage. The project combines modern AI capabilities with ancient wisdom, making Sanskrit mantras accessible to everyone.

The core idea for VedMantra is my own, but I leveraged **Claude.ai** and **ChatGPT** to assist with the development and writing of this project.

## 🤝 How to Contribute

Want to help expand VedMantra's knowledge base?

### 📚 **Content Contributions:**
- Add new mantras with accurate meanings
- Provide cultural context and usage information
- Suggest categorizations (morning, evening, specific deities)
- Share regional variations and pronunciations

### 💻 **Technical Improvements:**
- Add voice recognition for pronunciation practice
- Implement offline text-to-speech options
- Create GUI version for easier use
- Add audio quality enhancements

### 🌐 **Localization:**
- Translate to other Indian languages
- Add regional script support (Tamil, Telugu, etc.)
- Include cultural variations from different regions

### 📖 **Educational Content:**
- Create beginner guides to Sanskrit pronunciation
- Add historical context about mantras
- Develop learning paths for different skill levels

## ⚠️ Important Notes

### Cultural Respect:
- VedMantra is designed as an educational and spiritual tool
- Please approach Sanskrit mantras with respect and understanding
- While technology helps learning, personal guidance from teachers is invaluable
- Use mantras mindfully, understanding their sacred nature

### Technical Considerations:
- Internet connection required for gTTS functionality
- Audio quality depends on your device's speakers
- Sanskrit fonts may need to be installed for proper display

## 🎮 Ready to Start Your Sanskrit Journey?

Download VedMantra, run `python main.py`, and begin exploring the beautiful world of Sanskrit mantras!

**May this journey bring you peace, knowledge, and cultural connection.** 🕉️✨

---
*"यत्र नार्यस्तु पूज्यन्ते रमन्ते तत्र देवताः" - Where knowledge is honored, there the divine resides.*

### Quick Start Command:
```bash
git clone [your-repo-url]
cd vedmantra
pip install gtts rich playsound
python main.py
```

**Start your spiritual tech journey today!** 🪔🙏