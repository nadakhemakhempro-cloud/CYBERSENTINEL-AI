
import re
import math
import pandas as pd
from collections import Counter

# Features utilisées pendant l'entraînement
FEATURE_COLUMNS = [
    'query_length',
    'word_count',
    'special_char_count',
    'digit_count',
    'contains_select',
    'contains_union',
    'contains_insert',
    'contains_update',
    'contains_delete',
    'contains_where',
    'contains_and',
    'contains_or',
    'keyword_ratio',
    'contains_double_dash',
    'contains_comment',
    'contains_semicolon',
    'contains_single_quote',
    'contains_double_quote',
    'contains_equals',
    'contains_sleep',
    'max_word_length',
    'min_word_length',
    'uppercase_count',
    'special_char_ratio',
    'Query_Entropy',
    'Query_Digit_Ratio'
]

def extract_features(query):

    query = str(query)

    # Extraction des mots
    words = re.findall(r'\b\w+\b', query)

    # Extraction des caractères spéciaux
    special_chars = re.findall(r'[^a-zA-Z0-9\s]', query)

    # Extraction des chiffres
    digits = re.findall(r'\d', query)

    # Mots-clés SQL
    keywords = [
        'select', 'union', 'insert', 'update',
        'delete', 'where', 'and', 'or', 'sleep'
    ]

    query_lower = query.lower()

    keyword_count = sum(
        len(re.findall(r'\b' + keyword + r'\b', query_lower))
        for keyword in keywords
    )

    # Entropie de Shannon des caractères
    counts = Counter(query)
    entropy = 0

    if query:
        for count in counts.values():
            probability = count / len(query)
            entropy -= probability * math.log2(probability)

    # Calcul des features
    features = {
        'query_length': len(query),

        'word_count': len(words),

        'special_char_count': len(special_chars),

        'digit_count': len(digits),

        'contains_select': int(bool(re.search(r'\bselect\b', query_lower))),
        'contains_union': int(bool(re.search(r'\bunion\b', query_lower))),
        'contains_insert': int(bool(re.search(r'\binsert\b', query_lower))),
        'contains_update': int(bool(re.search(r'\bupdate\b', query_lower))),
        'contains_delete': int(bool(re.search(r'\bdelete\b', query_lower))),
        'contains_where': int(bool(re.search(r'\bwhere\b', query_lower))),
        'contains_and': int(bool(re.search(r'\band\b', query_lower))),
        'contains_or': int(bool(re.search(r'\bor\b', query_lower))),

        'keyword_ratio': keyword_count / len(words) if words else 0,

        'contains_double_dash': int('--' in query),

        'contains_comment': int(
            '--' in query or '/*' in query or '#' in query
        ),

        'contains_semicolon': int(';' in query),

        'contains_single_quote': int("'" in query),

        'contains_double_quote': int('"' in query),

        'contains_equals': int('=' in query),

        'contains_sleep': int(bool(re.search(r'\bsleep\b', query_lower))),

        'max_word_length': max(map(len, words)) if words else 0,

        'min_word_length': min(map(len, words)) if words else 0,

        'uppercase_count': sum(1 for c in query if c.isupper()),

        'special_char_ratio': len(special_chars) / len(query) if query else 0,

        'Query_Entropy': entropy,

        'Query_Digit_Ratio': len(digits) / len(query) if query else 0
    }

    return pd.DataFrame([features], columns=FEATURE_COLUMNS)
