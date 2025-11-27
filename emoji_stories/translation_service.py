import random
import re
from .translation_rule import TranslationRule


class TranslationService:
    def __init__(self):
        self.translation_rules = self._load_translation_rules()
        self.emoji_meanings = self._load_emoji_meanings()

    def _load_translation_rules(self):
        """Load predefined translation rules for emoji sequences"""
        return [
            # Animals and food
            TranslationRule(
                pattern=["🐱", "🐟"],
                templates=[
                    "The cat spotted its favorite meal",
                    "Feline fishing adventures begin",
                    "A hungry cat eyes the perfect catch",
                ],
            ),
            TranslationRule(
                pattern=["🐶", "🦴"],
                templates=[
                    "The dog found the ultimate treasure",
                    "Puppy discovers bone paradise",
                    "A good boy gets his reward",
                ],
            ),
            # Weather and activities
            TranslationRule(
                pattern=["🏃", "🌧️"],
                templates=[
                    "Someone ran from the rain",
                    "Quick dash through the storm",
                    "Racing against nature's shower",
                ],
            ),
            TranslationRule(
                pattern=["☀️", "🏖️"],
                templates=[
                    "Perfect beach day vibes",
                    "Sun meets sand in harmony",
                    "Paradise found under golden rays",
                ],
            ),
            # Romance and emotions
            TranslationRule(
                pattern=["💕", "😍"],
                templates=[
                    "Love is in the air",
                    "Hearts flutter with joy",
                    "Cupid strikes again",
                ],
            ),
            TranslationRule(
                pattern=["😢", "🌈"],
                templates=[
                    "After tears comes beauty",
                    "Sadness transforms into hope",
                    "The storm passes, revealing wonder",
                ],
            ),
            # Food adventures
            TranslationRule(
                pattern=["🍕", "😋"],
                templates=[
                    "Pizza brings pure joy",
                    "Cheesy happiness delivered",
                    "The perfect slice of heaven",
                ],
            ),
            TranslationRule(
                pattern=["🍰", "🎉"],
                templates=[
                    "Celebration calls for cake",
                    "Sweet moments deserve sweetness",
                    "Party time with sugary delights",
                ],
            ),
            # Technology and modern life
            TranslationRule(
                pattern=["📱", "😴"],
                templates=[
                    "Late-night scrolling session",
                    "Digital world meets dreamland",
                    "Phone addiction strikes again",
                ],
            ),
            TranslationRule(
                pattern=["💻", "☕"],
                templates=[
                    "Coding fuel activated",
                    "Productivity powered by caffeine",
                    "The developer's essential combo",
                ],
            ),
        ]

    def _load_emoji_meanings(self):
        """Load individual emoji meanings for fallback translation"""
        return {
            # Emotions and faces
            "😊": ["happiness", "joy", "smile", "contentment"],
            "😢": ["sadness", "tears", "sorrow", "disappointment"],
            "😍": ["love", "adoration", "heart eyes", "infatuation"],
            "😡": ["anger", "fury", "rage", "frustration"],
            "😴": ["sleep", "tiredness", "rest", "dreaming"],
            "🤔": ["thinking", "contemplation", "wondering", "pondering"],
            
            # Animals
            "🐶": ["dog", "puppy", "loyalty", "friendship"],
            "🐱": ["cat", "kitten", "independence", "mystery"],
            "🦁": ["lion", "courage", "strength", "majesty"],
            "🐰": ["rabbit", "cuteness", "innocence", "playfulness"],
            "🐻": ["bear", "strength", "protection", "wilderness"],
            
            # Nature
            "🌟": ["star", "brilliance", "wonder", "aspiration"],
            "🌈": ["rainbow", "hope", "beauty", "diversity"],
            "🌧️": ["rain", "freshness", "renewal", "melancholy"],
            "☀️": ["sun", "warmth", "energy", "positivity"],
            "🌙": ["moon", "mystery", "romance", "dreams"],
            
            # Food
            "🍕": ["pizza", "satisfaction", "sharing", "indulgence"],
            "🍰": ["cake", "celebration", "sweetness", "special moments"],
            "🍎": ["apple", "health", "freshness", "knowledge"],
            "🍔": ["burger", "comfort food", "indulgence", "satisfaction"],
            
            # Objects and technology
            "📱": ["phone", "communication", "connectivity", "modern life"],
            "💻": ["computer", "work", "technology", "productivity"],
            "🚗": ["car", "journey", "freedom", "adventure"],
            "🏠": ["home", "comfort", "family", "belonging"],
            
            # Activities
            "🏃": ["running", "exercise", "urgency", "movement"],
            "🎵": ["music", "rhythm", "emotion", "creativity"],
            "🎉": ["party", "celebration", "excitement", "joy"],
            "📚": ["books", "learning", "knowledge", "wisdom"],
        }

    def translate(self, emoji_sequence):
        """Translate emoji sequence to story"""
        if not emoji_sequence:
            return "An empty story waiting to be told."
        
        # Try to match with predefined patterns
        translation = self._match_patterns(emoji_sequence)
        if translation:
            return translation
        
        # Fall back to individual emoji meanings
        return self._fallback_translation(emoji_sequence)

    def _match_patterns(self, emoji_sequence):
        """Match emoji sequence with predefined patterns"""
        sequence_str = "".join(emoji_sequence)
        
        for rule in self.translation_rules:
            pattern_str = "".join(rule.pattern)
            if pattern_str in sequence_str:
                return random.choice(rule.templates)
        
        return None

    def _fallback_translation(self, emoji_sequence):
        """Generate translation from individual emoji meanings"""
        meanings = []
        
        for emoji in emoji_sequence:
            if emoji in self.emoji_meanings:
                meaning = random.choice(self.emoji_meanings[emoji])
                meanings.append(meaning)
            else:
                meanings.append("something mysterious")
        
        if len(meanings) == 1:
            return f"A story about {meanings[0]}."
        elif len(meanings) == 2:
            return f"A tale of {meanings[0]} and {meanings[1]}."
        elif len(meanings) == 3:
            return f"An adventure involving {meanings[0]}, {meanings[1]}, and {meanings[2]}."
        else:
            main_elements = meanings[:3]
            return f"An epic story featuring {', '.join(main_elements)} and many more elements."

    def validate_emoji_sequence(self, emoji_sequence):
        """Validate emoji sequence"""
        if not emoji_sequence:
            return False
        
        if len(emoji_sequence) > 50:
            return False
        
        # Basic emoji validation (simplified)
        emoji_pattern = re.compile(
            r'[\U0001F600-\U0001F64F]|'  # emoticons
            r'[\U0001F300-\U0001F5FF]|'  # symbols & pictographs
            r'[\U0001F680-\U0001F6FF]|'  # transport & map symbols
            r'[\U0001F1E0-\U0001F1FF]|'  # flags
            r'[\U00002600-\U000027BF]|'  # misc symbols
            r'[\U0001F900-\U0001F9FF]'   # supplemental symbols
        )
        
        for emoji in emoji_sequence:
            if not emoji_pattern.search(emoji):
                return False
        
        return True

    def get_story_themes(self, emoji_sequence):
        """Extract themes from emoji sequence"""
        themes = []
        
        for emoji in emoji_sequence:
            if emoji in self.emoji_meanings:
                themes.extend(self.emoji_meanings[emoji])
        
        # Remove duplicates and return unique themes
        unique_themes = list(set(themes))
        return unique_themes[:5]  # Return top 5 themes