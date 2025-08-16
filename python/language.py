from langcodes import Language, find
from typing import Optional
import re

# Simple language detection patterns
LANGUAGE_PATTERNS = {
    'en': r'\b(the|and|or|but|in|on|at|to|for|of|with|by)\b',
    'es': r'\b(el|la|los|las|y|o|pero|en|con|por|para|de|del|al)\b',
    'fr': r'\b(le|la|les|et|ou|mais|en|avec|par|pour|de|du|au)\b',
    'de': r'\b(der|die|das|und|oder|aber|in|mit|von|für|zu|den|dem)\b',
    'it': r'\b(il|la|gli|le|e|o|ma|in|con|per|di|dal|al)\b',
    'pt': r'\b(o|a|os|as|e|ou|mas|em|com|por|para|de|do|ao)\b'
}


def init_language(credentials: Optional[dict] = None) -> None:
    """
    Initialize language detection (no external API needed)

    :param credentials: not used in this implementation
    """
    pass


def translate(text: str, to: str) -> str:
    """
    Simple translation using patterns (basic implementation)
    For production use, consider integrating with Gemini's translation capabilities

    :param text: text to translate
    :param to: ISO 639-1 code of the language to translate the text to
    :return: translated text (placeholder for now)
    """
    # This is a placeholder - you can integrate with Gemini's translation capabilities
    # For now, return the original text with a note
    return f"[Translation to {to}]: {text}"


def detect_language(text: str) -> str:
    """
    Detect language of text using simple pattern matching

    :param text: a string
    :return: ISO 639-1 code of the language detected (as string)
    """
    text_lower = text.lower()
    
    # Count matches for each language pattern
    scores = {}
    for lang_code, pattern in LANGUAGE_PATTERNS.items():
        matches = len(re.findall(pattern, text_lower))
        scores[lang_code] = matches
    
    # Return the language with the most matches, default to English
    if scores:
        detected_lang = max(scores, key=scores.get)
        if scores[detected_lang] > 0:
            return detected_lang
    
    return 'en'  # Default to English


def is_text_of_language(text: str, language_code: str) -> bool:
    """
    Whether or not the text is written in this language

    :param text: a string
    :param language_code: ISO 639-1 code of the language
    :return: True or False
    """
    return detect_language(text) == language_code


def language_name_to_iso6391(language_name: str) -> str:
    """
    Convert language name to ISO 639-1 code
    i.e.: English -> en

    :param language_name: string
    :return: ISO 639-1 code (as string)
    """
    return find(language_name).language


def iso6391_to_language_name(language_code: str, name_in_same_language: bool = False) -> str:
    """
    Convert ISO 639-1 code to language name

    :param language_code: ISO 639-1 code (as string)
    :param name_in_same_language: if True, name is returned in that language. Otherwise, name returns in English
                                  True: fr -> Français | False: fr -> French
    :return: language name
    """
    display_lang = language_code if name_in_same_language else "en"
    return Language.get(language_code).display_name(display_lang)


def locale_code_to_language(locale_code: str, name_in_same_language: bool = False):
    """
    Convert language code and locale (i.e. "fr-FR") to language name

    :param locale_code: string
    :param name_in_same_language: if True, name is returned in that language. Otherwise, name returns in English
                                  True: es-US -> Español (Estados Unidos) | False:es-US -> Spanish (United States)
    :return: language name
    """
    display_lang = locale_code.split('-')[0] if name_in_same_language else "en"
    return Language.get(locale_code).display_name(display_lang).title()
