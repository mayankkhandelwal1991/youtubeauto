"""Built-in niche presets. A channel config can override any of these fields.

category_id: YouTube video category (27 Education, 28 Science & Technology, 24 Entertainment,
22 People & Blogs, 26 Howto & Style). made_for_kids must be True for content aimed at children
(COPPA); YouTube then turns off comments and personalised ads.
"""
from __future__ import annotations

NICHES = {
    'kids_education': {
        'label': 'Kids education',
        'category_id': '27',
        'made_for_kids': True,
        'audience': 'children aged 4 to 10 and their parents',
        'style': ('Simple words, short sentences, warm and encouraging. One clear fact or question per segment. '
                  'Nothing scary, no violence, no brands, no links, no requests for personal information.'),
        'topics': ['animals', 'space', 'the human body', 'plants', 'weather', 'numbers', 'shapes', 'oceans',
                   'dinosaurs', 'inventions', 'world countries', 'good habits'],
        'tags': ['kids learning', 'educational videos for kids', 'learn with fun', 'kids quiz', 'facts for kids'],
        'palette': ['#4FC3F7', '#FFD54F', '#81C784', '#BA68C8', '#FF8A65'],
    },
    'tech': {
        'label': 'Tech',
        'category_id': '28',
        'made_for_kids': False,
        'audience': 'curious adults who like technology but are not engineers',
        'style': 'Clear and concrete, no hype. Explain one idea well with a real example. Avoid claims you cannot support.',
        'topics': ['how something everyday works', 'a useful phone or PC tip', 'a computing concept explained simply',
                   'a short history of a technology', 'internet safety', 'a myth about technology'],
        'tags': ['tech', 'technology explained', 'tech tips', 'how it works'],
        'palette': ['#0F172A', '#38BDF8', '#22D3EE', '#A78BFA', '#F472B6'],
    },
    'facts': {
        'label': 'Facts',
        'category_id': '27',
        'made_for_kids': False,
        'audience': 'a general audience that enjoys surprising, true facts',
        'style': 'Surprising but true. State facts that are well established; no rumours. Fast pace, strong hook.',
        'topics': ['nature', 'the human body', 'space', 'history', 'animals', 'geography', 'food', 'language'],
        'tags': ['facts', 'did you know', 'amazing facts', 'interesting facts'],
        'palette': ['#1E293B', '#F59E0B', '#10B981', '#EF4444', '#3B82F6'],
    },
    'motivation': {
        'label': 'Motivation',
        'category_id': '22',
        'made_for_kids': False,
        'audience': 'adults looking for practical encouragement',
        'style': ('Grounded and practical, not preachy. One idea with a small action the viewer can take today. '
                  'If you quote someone, only use quotes you are confident are correctly attributed; otherwise do not attribute.'),
        'topics': ['habits', 'discipline', 'dealing with failure', 'focus', 'starting small', 'consistency', 'gratitude'],
        'tags': ['motivation', 'self improvement', 'mindset', 'habits'],
        'palette': ['#111827', '#F97316', '#FACC15', '#E5E7EB', '#60A5FA'],
    },
    'history': {
        'label': 'History',
        'category_id': '27',
        'made_for_kids': False,
        'audience': 'a general audience interested in history',
        'style': 'Accurate and vivid. Give dates and places when known. Do not invent quotes or details.',
        'topics': ['an event that changed the world', 'an ancient civilisation', 'an invention and its inventor',
                   'a lesser-known historical figure', 'the origin of an everyday thing'],
        'tags': ['history', 'history facts', 'world history', 'on this day'],
        'palette': ['#3F2E1E', '#D4A373', '#FEFAE0', '#A98467', '#6C584C'],
    },
    'entertainment': {
        'label': 'Entertainment',
        'category_id': '24',
        'made_for_kids': False,
        'audience': 'a general audience looking for light, fun content',
        'style': 'Playful and upbeat. Riddles, would-you-rather, quick quizzes, fun lists. Keep it family friendly.',
        'topics': ['riddles', 'would you rather', 'guess the answer', 'fun list', 'brain teaser'],
        'tags': ['fun', 'riddles', 'quiz', 'brain teasers'],
        'palette': ['#7C3AED', '#F472B6', '#FDE047', '#34D399', '#60A5FA'],
    },
}


def get(niche):
    if niche not in NICHES:
        raise KeyError('Unknown niche %r. Choose one of: %s' % (niche, ', '.join(sorted(NICHES))))
    return NICHES[niche]
