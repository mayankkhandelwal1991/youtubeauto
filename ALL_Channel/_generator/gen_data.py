"""Writes ALL_Channel/: one folder per channel with setup text, starter scripts and a ytauto config."""
import json
import os
import sys

TZ = 'Asia/Kolkata'

CH = [
 dict(slug='daily-fact-dose', name='Daily Fact Dose', handle='DailyFactDose', alt=['DailyFactDoseHQ', 'FactDoseDaily'],
      niche='facts', time='08:00', category='Education',
      tagline='One surprising fact every day, in under a minute.',
      desc="""Your daily dose of surprising, true facts, in under 60 seconds.

Every day we pick one fact about science, the human body, food, places or everyday things, and explain it simply and quickly. Learn something new with your morning tea.

New Short every day at 8:00 AM (IST).
Subscribe and turn on notifications so you never miss a fact.

Have a fact you want us to cover? Write it in the comments.""",
      keywords='facts, daily facts, did you know, amazing facts, interesting facts, fun facts, science facts, shorts, general knowledge, learn something new',
      banner='DAILY FACT DOSE  |  One surprising fact. Every day.  |  New Short daily 8 AM',
      logo='A bold yellow lightbulb on a dark navy circle, with "DFD" in white below the bulb.',
      colors='Navy #14213D, yellow #FCA311, white',
      playlists=['Science Facts', 'Food Facts', 'Human Body Facts', 'Facts About Places'],
      hashtags=['#shorts', '#facts', '#didyouknow'],
      scripts=[
       ('001-honey-never-spoils', 'Honey can last for thousands of years', 'honey, food facts, science, did you know', 'HONEY THAT NEVER SPOILS?',
        'Why honey can sit in a jar for thousands of years and still be safe to eat.',
        [('Honey that never spoils?', 'Archaeologists have found pots of honey in ancient Egyptian tombs, thousands of years old.'),
         ('Still edible', 'And that honey was reportedly still safe to eat.'),
         ('Why?', 'Honey has very little water and is quite acidic, so bacteria and mould cannot grow in it.'),
         ('Bees help too', 'Bees add an enzyme that produces a little hydrogen peroxide, which also fights germs.'),
         ('Keep it sealed!', 'Just keep the lid closed. Honey pulls water from the air, and that is how it can go bad.'),
         ('Follow for a fact every day!', 'Follow for a new fact every day.')]),
       ('002-banana-is-a-berry', 'A banana is a berry, a strawberry is not', 'fruit, botany, food facts, science', 'BANANA = BERRY?',
        'Botanists have a very strict meaning of "berry", and it surprises almost everyone.',
        [('Is a banana a berry?', 'Here is a fact that sounds wrong: a banana is a berry.'),
         ('The botanist rule', 'To a botanist, a berry is a fruit that grows from one flower with one ovary, with seeds inside the flesh.'),
         ('Bananas pass', 'Bananas fit that rule. So do grapes, tomatoes and even kiwis.'),
         ('Strawberries fail', 'Strawberries do not. Their tiny seeds are on the outside, so they are not true berries.'),
         ('Which surprised you more?', 'Which one surprised you more? Tell me in the comments.')]),
       ('003-eiffel-tower-grows', 'The Eiffel Tower grows in summer', 'eiffel tower, paris, physics, science facts', 'IT GROWS IN SUMMER',
        'Thermal expansion makes the iron tower a little taller on hot days.',
        [('The tower that grows', 'The Eiffel Tower is a little taller in summer than in winter.'),
         ('Heat makes iron expand', 'It is made of iron, and iron expands when it gets hot.'),
         ('How much?', 'On a hot day the tower can grow by around fifteen centimetres.'),
         ('Then it shrinks', 'When it cools down, it shrinks back again.'),
         ('Follow for more facts!', 'Follow for a new fact every day.')]),
      ]),
 dict(slug='cosmos-in-a-minute', name='Cosmos in a Minute', handle='CosmosInAMinute', alt=['CosmosInAMin', 'CosmosMinuteDaily'],
      niche='facts', time='10:00', category='Science & Technology', category_id='28',
      tagline='Space, planets and the universe, explained in 60 seconds.',
      desc="""Space is huge, strange and beautiful. We explain it one minute at a time.

Planets, stars, black holes, the Moon, rockets and the big questions about our universe, explained simply with real science.

New Short every day at 10:00 AM (IST).
Subscribe and look up with us.

Which space question should we answer next? Ask in the comments.""",
      keywords='space, universe, astronomy, planets, solar system, black hole, nasa, space facts, cosmos, shorts, science',
      banner='COSMOS IN A MINUTE  |  The universe, one minute at a time  |  New Short daily 10 AM',
      logo='A small ringed planet in purple and orange on a black circle with a few white stars.',
      colors='Black #0B0C10, purple #6C3CE1, orange #FF8C42',
      playlists=['Planets', 'Stars & Black Holes', 'The Moon', 'Space Questions'],
      hashtags=['#shorts', '#space', '#universe'],
      scripts=[
       ('001-venus-day-longer-than-year', 'On Venus, a day is longer than a year', 'venus, planets, solar system, space facts', 'DAY > YEAR?',
        'Venus spins so slowly that one turn takes longer than one trip around the Sun.',
        [('A day longer than a year', 'On Venus, one day is longer than one year.'),
         ('Very slow spin', 'Venus takes about 243 Earth days to spin around once.'),
         ('Faster orbit', 'But it goes around the Sun in only about 225 Earth days.'),
         ('And backwards!', 'It also spins backwards compared to most planets, so the Sun rises in the west.'),
         ('Follow for more space!', 'Follow for a minute of space every day.')]),
       ('002-sunlight-8-minutes', 'You see the Sun as it was 8 minutes ago', 'sun, light, speed of light, space facts', '8 MINUTES OLD',
        'Light from the Sun takes about eight minutes to reach us.',
        [('You see the past', 'When you look at the Sun, you see it as it was about eight minutes ago.'),
         ('Light takes time', 'Light is the fastest thing there is, but the Sun is about 150 million kilometres away.'),
         ('8 min 20 sec', 'So sunlight needs about eight minutes and twenty seconds to reach Earth.'),
         ('Stars are older still', 'Light from other stars can take years, even thousands of years, to reach us.'),
         ('Never look at the Sun directly!', 'And never look straight at the Sun. Follow for more space facts.')]),
       ('003-neutron-star-teaspoon', 'A teaspoon of neutron star', 'neutron star, stars, astronomy, space facts', 'HEAVIEST SPOON EVER',
        'Neutron stars are so dense that a teaspoon of one would weigh around a billion tonnes.',
        [('The heaviest teaspoon', 'A teaspoon of neutron star would weigh around a billion tonnes.'),
         ('What is a neutron star?', 'It is what can be left after a giant star explodes.'),
         ('Squeezed tight', 'More mass than our Sun is crushed into a ball about the size of a city.'),
         ('Super fast spin', 'Some of them spin hundreds of times every second.'),
         ('Follow for more!', 'Follow for a minute of space every day.')]),
      ]),
 dict(slug='tech-made-simple', name='Tech Made Simple', handle='TechMadeSimpleDaily', alt=['TechMadeSimpleHQ', 'SimpleTechMinute'],
      niche='tech', time='12:00', category='Science & Technology',
      tagline='Everyday tech tips and explainers in plain words.',
      desc="""Technology explained in plain words, in under a minute.

Phone tips, internet safety, how gadgets work and the small tricks that make tech easier, for everyone, no jargon.

New Short every day at 12:00 PM (IST).
Subscribe and make your tech easier.

Stuck with something? Ask in the comments and we may make a video about it.""",
      keywords='tech tips, technology, smartphone tips, how it works, internet safety, gadgets, android tips, iphone tips, tech explained, shorts',
      banner='TECH MADE SIMPLE  |  Tech tips in plain words  |  New Short daily 12 PM',
      logo='A white rounded "T" shaped like a phone outline on a bright teal circle.',
      colors='Teal #00A6A6, dark grey #1F2933, white',
      playlists=['Phone Tips', 'Internet Safety', 'How It Works', 'Quick Fixes'],
      hashtags=['#shorts', '#tech', '#techtips'],
      scripts=[
       ('001-battery-20-80', 'Make your phone battery last longer', 'battery, phone tips, smartphone, tech tips', 'SAVE YOUR BATTERY',
        'Simple habits that help a lithium-ion phone battery age more slowly.',
        [('Make your battery last longer', 'Three habits that help your phone battery age more slowly.'),
         ('1. Avoid heat', 'Heat is the biggest enemy. Do not charge your phone in the sun or under a pillow.'),
         ('2. Stay in the middle', 'Lithium-ion batteries are happiest between about 20 and 80 percent.'),
         ('3. Use optimised charging', 'Many phones have an optimised or adaptive charging setting. Turn it on.'),
         ('Save this for later!', 'Save this video, and follow for a tech tip every day.')]),
       ('002-padlock-meaning', 'What the padlock in your browser really means', 'https, internet safety, browser, security', 'PADLOCK = SAFE?',
        'The padlock means the connection is encrypted, not that the website is honest.',
        [('Does the padlock mean safe?', 'That little padlock next to a website address. Does it mean the site is safe?'),
         ('It means encrypted', 'It means HTTPS: your connection to the site is encrypted, so others cannot read it on the way.'),
         ('Not that it is honest', 'But scam sites can have a padlock too. It does not tell you who runs the site.'),
         ('Check the address', 'Always check the spelling of the address before you type a password.'),
         ('Follow for more tips!', 'Follow for a tech tip every day.')]),
       ('003-why-restart-works', 'Why restarting fixes so many problems', 'restart, troubleshooting, computer, phone', 'WHY RESTART WORKS',
        'A restart clears memory and stuck programs so everything starts fresh.',
        [('Why does restarting work?', 'Turn it off and on again. Why does that fix so many problems?'),
         ('Memory gets messy', 'While a device runs, apps fill up memory and some get stuck.'),
         ('A fresh start', 'A restart clears the memory and starts every program again from a clean state.'),
         ('Try it first', 'So when something acts strange, a restart is a great first step.'),
         ('Follow for more!', 'Follow for a tech tip every day.')]),
      ]),
 dict(slug='ai-tools-explained', name='AI Tools Explained', handle='AIToolsExplained', alt=['AIExplainedSimply', 'AIToolsMinute'],
      niche='tech', time='14:00', category='Science & Technology',
      tagline='How AI works and how to use it well, in 60 seconds.',
      desc="""Artificial intelligence, explained simply.

How AI chatbots and image tools work, how to write better prompts, what AI is good and bad at, and how to use it safely at work and study.

New Short every day at 2:00 PM (IST).
Subscribe to understand AI, without the hype.

What do you want to know about AI? Ask in the comments.""",
      keywords='ai, artificial intelligence, chatbot, prompt tips, ai tools, machine learning, how ai works, ai explained, shorts, technology',
      banner='AI TOOLS EXPLAINED  |  AI made simple, no hype  |  New Short daily 2 PM',
      logo='A simple white circuit-brain icon on a gradient blue-to-violet circle.',
      colors='Blue #2563EB, violet #7C3AED, white',
      playlists=['How AI Works', 'Prompt Tips', 'Using AI Safely'],
      hashtags=['#shorts', '#ai', '#artificialintelligence'],
      scripts=[
       ('001-what-is-an-llm', 'What is a large language model?', 'ai, llm, chatbot, how ai works', 'HOW CHATBOTS WORK',
        'AI chatbots are built on large language models. Here is the idea in one minute.',
        [('How do AI chatbots work?', 'Most AI chatbots are built on something called a large language model.'),
         ('Trained on text', 'It learns from a huge amount of text, finding patterns in how words go together.'),
         ('Predicting the next word', 'When you ask it something, it writes an answer piece by piece, predicting what should come next.'),
         ('Patterns, not a database', 'It is not looking answers up in a database. That is why it can sometimes be wrong.'),
         ('Follow for more AI!', 'Follow to understand AI, one minute a day.')]),
       ('002-why-ai-makes-mistakes', 'Why AI sometimes makes things up', 'ai, hallucination, chatbot, ai safety', 'AI CAN BE WRONG',
        'AI can write confident answers that are wrong. Here is why, and what to do.',
        [('Why does AI make things up?', 'Sometimes an AI chatbot gives an answer that sounds sure, but is wrong.'),
         ('It writes what sounds right', 'It produces text that fits the pattern, and that is not always the truth.'),
         ('Called a hallucination', 'People call this a hallucination.'),
         ('Check what matters', 'For health, money, law or anything important, check with a trusted source.'),
         ('Follow for more AI tips!', 'Follow for an AI tip every day.')]),
       ('003-better-prompts', 'Write better AI prompts in 4 steps', 'prompt tips, ai, chatbot, productivity', 'BETTER PROMPTS',
        'Four things to include in a prompt to get much better answers from AI.',
        [('Better prompts in 4 steps', 'Want better answers from AI? Put these four things in your prompt.'),
         ('1. Context', 'Who you are and what the situation is.'),
         ('2. Goal', 'What exactly you want it to do.'),
         ('3. Format', 'How the answer should look, like a list, a table or a short email.'),
         ('4. An example', 'If you can, show an example of what good looks like.'),
         ('Save this!', 'Save this, and follow for an AI tip every day.')]),
      ]),
 dict(slug='morning-mindset-daily', name='Morning Mindset Daily', handle='MorningMindsetDaily', alt=['MorningMindsetHQ', 'DailyMindsetMinute'],
      niche='motivation', time='06:30', category='People & Blogs',
      tagline='Start your day with one useful idea.',
      desc="""One useful idea to start your morning.

Habits, focus, discipline and calm, explained in under a minute so you can use them the same day.

New Short every morning at 6:30 AM (IST).
Subscribe and build a better day, one morning at a time.

What are you working on this year? Share it in the comments.""",
      keywords='motivation, morning motivation, habits, self improvement, discipline, productivity, mindset, focus, success, shorts',
      banner='MORNING MINDSET DAILY  |  One idea to start your day  |  New Short daily 6:30 AM',
      logo='A rising sun in warm orange over a simple line, on a cream circle.',
      colors='Orange #F97316, cream #FFF7ED, charcoal #1C1917',
      playlists=['Habits', 'Focus', 'Discipline', 'Morning Routine'],
      hashtags=['#shorts', '#motivation', '#mindset'],
      scripts=[
       ('001-two-minute-rule', 'The two-minute rule for new habits', 'habits, motivation, productivity, self improvement', 'THE 2-MINUTE RULE',
        'Make a new habit so small it takes two minutes, and you will actually start.',
        [('The two-minute rule', 'Want to build a new habit? Make it take two minutes.'),
         ('Start tiny', 'Want to read more? Read one page. Want to exercise? Put on your shoes.'),
         ('Starting is the hard part', 'Once you start, it is much easier to keep going.'),
         ('Show up first', 'Master showing up first. Then make it bigger.'),
         ('What will you start today?', 'What will you start today? Follow for a new idea every morning.')]),
       ('002-one-percent-better', 'Get 1% better every day', 'improvement, habits, motivation, compounding', '1% BETTER',
        'Small daily improvements compound into huge change over a year.',
        [('Just 1% better', 'What happens if you get just one percent better every day?'),
         ('The maths', 'One point zero one, multiplied by itself 365 times, is about 37.'),
         ('37 times better', 'That is about thirty-seven times better after one year.'),
         ('Small steps win', 'You do not need a big change today. You need a small one, every day.'),
         ('Follow for daily motivation', 'Follow for a new idea every morning.')]),
       ('003-dont-break-the-chain', "Don't break the chain", 'habits, consistency, motivation, discipline', "DON'T BREAK THE CHAIN",
        'A simple calendar trick that keeps you consistent.',
        [("Don't break the chain", 'Here is a simple trick to stay consistent.'),
         ('Mark every day', 'Each day you do your habit, put a big X on your calendar.'),
         ('Watch the chain grow', 'After a few days you have a chain of Xs.'),
         ('Protect it', 'Now your only job is: do not break the chain.'),
         ('Start your chain today!', 'Start your chain today, and follow for more.')]),
      ]),
 dict(slug='history-in-60', name='History in 60', handle='HistoryIn60Sec', alt=['HistoryIn60Seconds', 'History60Daily'],
      niche='history', time='16:00', category='Education',
      tagline='Amazing true stories from history, in 60 seconds.',
      desc="""True stories from history, told in 60 seconds.

Ancient empires, strange wars, famous people, inventions and myths that are not true, all checked and told simply.

New Short every day at 4:00 PM (IST).
Subscribe and travel back in time every day.

Which period of history should we cover next? Tell us in the comments.""",
      keywords='history, history facts, ancient history, world history, history shorts, historical facts, ancient egypt, wars, myths, shorts',
      banner='HISTORY IN 60  |  True stories, 60 seconds  |  New Short daily 4 PM',
      logo='An hourglass in gold on a deep red circle with "60" in white.',
      colors='Deep red #7F1D1D, gold #D4A017, parchment #F5E6C8',
      playlists=['Ancient World', 'Strange Wars', 'History Myths', 'Famous People'],
      hashtags=['#shorts', '#history', '#historyfacts'],
      scripts=[
       ('001-shortest-war', 'The shortest war in history', 'history, war, zanzibar, history facts', '38-MINUTE WAR',
        'In 1896 Britain and Zanzibar fought a war that lasted under an hour.',
        [('The shortest war ever', 'The shortest war in recorded history lasted less than an hour.'),
         ('1896', 'It was in 1896, between Britain and Zanzibar, in East Africa.'),
         ('About 38 minutes', 'British ships fired on the palace, and the war was over in about 38 to 45 minutes.'),
         ('A new ruler', 'Britain then put its own choice of sultan in power.'),
         ('Follow for more history!', 'Follow for a story from history every day.')]),
       ('002-great-wall-from-space', 'Can you see the Great Wall from space?', 'great wall of china, myths, history, space', 'MYTH BUSTED',
        'A famous claim about the Great Wall of China is a myth.',
        [('Visible from space?', 'You have probably heard that the Great Wall of China can be seen from space.'),
         ('It is a myth', 'From orbit, astronauts say it is extremely hard, or impossible, to see with the naked eye.'),
         ('Too narrow', 'The wall is very long, but only a few metres wide, and similar in colour to the land.'),
         ('Still amazing', 'It is still one of the greatest structures people ever built.'),
         ('Follow for more myths busted!', 'Follow for a story from history every day.')]),
       ('003-cleopatra-and-the-moon', 'Cleopatra and the Moon landing', 'cleopatra, ancient egypt, pyramids, history facts', 'CLEOPATRA + MOON?',
        'Cleopatra lived closer in time to the Moon landing than to the building of the Great Pyramid.',
        [('A mind-bending timeline', 'Cleopatra lived closer in time to the Moon landing than to the building of the Great Pyramid.'),
         ('The Great Pyramid', 'The Great Pyramid of Giza was built around 2560 BC.'),
         ('Cleopatra', 'Cleopatra died in 30 BC, about two and a half thousand years later.'),
         ('The Moon landing', 'The Moon landing in 1969 was about two thousand years after her.'),
         ('Follow for more history!', 'Follow for a story from history every day.')]),
      ]),
 dict(slug='little-learners-abc', name='Little Learners ABC', handle='LittleLearnersABC', alt=['LittleLearnersKids', 'LittleLearnersTV'],
      niche='kids_education', time='17:00', category='Education', kids=True,
      tagline='Colours, shapes, numbers and letters for little ones.',
      desc="""Happy, simple learning for little ones.

Colours, shapes, numbers, letters and animals in short, bright videos for young children to watch with a grown-up.

New video every day at 5:00 PM (IST).
Made for kids.""",
      keywords='kids learning, preschool, toddler learning, colours for kids, shapes for kids, numbers, abc, learning for kids, kindergarten, nursery',
      banner='LITTLE LEARNERS ABC  |  Colours, shapes, numbers & letters  |  New video daily',
      logo='Three colourful building blocks spelling "ABC" on a light blue circle.',
      colors='Sky blue #7DD3FC, sunny yellow #FDE047, red #F87171, green #4ADE80',
      playlists=['Colours', 'Shapes', 'Numbers', 'Letters'],
      hashtags=['#kidslearning', '#preschool'],
      scripts=[
       ('001-rainbow-colours', 'Colours of the rainbow', 'colours, rainbow, kids learning, preschool', 'RAINBOW COLOURS',
        'Learn the seven colours of the rainbow.',
        [("Let's learn the rainbow!", "Hello friends! Let's learn the colours of the rainbow."),
         ('Red, Orange, Yellow', 'Red. Orange. Yellow.'),
         ('Green, Blue', 'Green. Blue.'),
         ('Indigo, Violet', 'Indigo. Violet.'),
         ('Seven colours!', 'That is seven colours! Can you say them with me?'),
         ('Great job!', 'Great job! See you next time.')]),
       ('002-shapes', 'Let us learn shapes', 'shapes, kids learning, preschool, toddler', 'LEARN SHAPES',
        'Circle, square, triangle and rectangle for little learners.',
        [("Let's learn shapes!", "Hello friends! Let's learn some shapes."),
         ('Circle', 'A circle is round, like a ball.'),
         ('Square', 'A square has four sides that are all the same.'),
         ('Triangle', 'A triangle has three sides.'),
         ('Rectangle', 'A rectangle has four sides, two long and two short, like a door.'),
         ('Great job!', 'Great job! Can you find a circle near you?')]),
       ('003-count-to-five', 'Count to five', 'counting, numbers, kids learning, preschool', 'COUNT TO 5',
        'Count from one to five with little learners.',
        [("Let's count!", "Hello friends! Let's count to five."),
         ('1', 'One.'),
         ('2', 'Two.'),
         ('3', 'Three.'),
         ('4', 'Four.'),
         ('5', 'Five! Hold up five fingers. Great job!')]),
      ]),
 dict(slug='wild-animal-facts', name='Wild Animal Facts', handle='WildAnimalFactsDaily', alt=['WildAnimalFactsHQ', 'AnimalFactMinute'],
      niche='facts', time='18:00', category='Education',
      tagline='Weird and wonderful animal facts, every day.',
      desc="""The animal kingdom is full of surprises.

Weird bodies, clever tricks and amazing records from animals around the world, from the deep ocean to the jungle, in under a minute.

New Short every day at 6:00 PM (IST).
Subscribe for your daily animal fact.

Which animal should we cover next? Tell us in the comments.""",
      keywords='animals, animal facts, wildlife, nature, ocean animals, wild animals, amazing animals, did you know, shorts, zoology',
      banner='WILD ANIMAL FACTS  |  Weird & wonderful animals  |  New Short daily 6 PM',
      logo='A green paw print on a white circle with a leaf behind it.',
      colors='Jungle green #166534, leaf #84CC16, white',
      playlists=['Ocean Animals', 'Jungle Animals', 'Animal Records', 'Weird Animals'],
      hashtags=['#shorts', '#animals', '#animalfacts'],
      scripts=[
       ('001-octopus-three-hearts', 'An octopus has three hearts', 'octopus, ocean animals, animal facts, science', '3 HEARTS!',
        'Octopuses have three hearts and blue blood.',
        [('Three hearts?', 'An octopus has three hearts.'),
         ('Two for the gills', 'Two hearts pump blood through the gills, where it picks up oxygen.'),
         ('One for the body', 'The third heart pumps blood to the rest of the body.'),
         ('Blue blood', 'And its blood is blue, because it uses copper, not iron, to carry oxygen.'),
         ('Follow for more animals!', 'Follow for an animal fact every day.')]),
       ('002-flamboyance', 'A group of flamingos is called a flamboyance', 'flamingo, birds, animal facts, words', 'A FLAMBOYANCE!',
        'The name for a group of flamingos, and why they are pink.',
        [('A flamboyance!', 'A group of flamingos is called a flamboyance.'),
         ('Born grey', 'Flamingo chicks are not pink. They are grey or white.'),
         ('Pink from food', 'They turn pink from pigments in the algae and tiny shrimp they eat.'),
         ('One leg', 'And they often rest standing on just one leg.'),
         ('Follow for more!', 'Follow for an animal fact every day.')]),
       ('003-elephants-cannot-jump', 'Why elephants cannot jump', 'elephant, animals, animal facts, wildlife', "ELEPHANTS CAN'T JUMP",
        'Adult elephants are one of the few mammals that cannot jump.',
        [("Elephants can't jump", 'An adult elephant cannot jump.'),
         ('Too heavy', 'They can weigh several tonnes, and their legs are built to hold that weight.'),
         ('Straight legs', 'Their leg bones point straight down, which is great for support but not for springing.'),
         ('Always one foot down', 'Even when they move fast, at least one foot stays on the ground.'),
         ('Follow for more animals!', 'Follow for an animal fact every day.')]),
      ]),
 dict(slug='mind-facts-daily', name='Mind Facts Daily', handle='MindFactsDaily', alt=['MindFactsHQ', 'BrainFactsMinute'],
      niche='facts', time='20:00', category='Education',
      tagline='How your brain works, and how to use it better.',
      desc="""How your mind really works, backed by research.

Memory, learning, attention and habits: one idea from psychology every day, with simple ways to use it in study, work and life.

New Short every day at 8:00 PM (IST).
Subscribe and understand your mind a little better every day.

This channel is for learning, not medical advice.""",
      keywords='psychology, psychology facts, brain, memory, study tips, learning, mind, how to study, human behaviour, shorts',
      banner='MIND FACTS DAILY  |  Your brain, explained  |  New Short daily 8 PM',
      logo='A simple pink brain outline on a dark indigo circle.',
      colors='Indigo #312E81, pink #EC4899, white',
      playlists=['Memory & Study', 'Habits', 'How We Think'],
      hashtags=['#shorts', '#psychology', '#brain'],
      scripts=[
       ('001-spacing-effect', 'Study less, remember more: the spacing effect', 'study tips, memory, psychology, learning', 'STUDY SMARTER',
        'Spreading out your study sessions helps you remember far more.',
        [('Remember more, study the same', 'There is a simple way to remember more without studying longer.'),
         ('The spacing effect', 'It is called the spacing effect.'),
         ('Spread it out', 'Studying something a little on several different days works better than one long session.'),
         ('Why?', 'Each time you come back after a gap, your brain has to work to recall it, and that makes the memory stronger.'),
         ('Follow for more!', 'Follow for an idea about your mind every day.')]),
       ('002-testing-effect', 'Test yourself to remember better', 'study tips, retrieval practice, memory, psychology', 'TEST YOURSELF',
        'Recalling information is one of the best ways to learn it.',
        [('Stop re-reading', 'Re-reading your notes feels useful, but it is not the best way to learn.'),
         ('Test yourself', 'Research shows that testing yourself works much better.'),
         ('The testing effect', 'Pulling an answer out of your memory makes it easier to find next time.'),
         ('Try this', 'Close the book and write down everything you remember. Then check.'),
         ('Follow for study tips!', 'Follow for an idea about your mind every day.')]),
       ('003-mere-exposure', 'Why we like what we see often', 'psychology, mere exposure effect, behaviour, marketing', 'WHY YOU LIKE IT',
        'Seeing something again and again tends to make us like it more.',
        [('Why do we like familiar things?', 'Why does a song you did not like at first become a favourite?'),
         ('The mere exposure effect', 'Psychologists call it the mere exposure effect.'),
         ('Familiar feels good', 'The more often we see or hear something, the more we tend to like it.'),
         ('Used everywhere', 'It is one reason ads repeat so often.'),
         ('Follow for more!', 'Follow for an idea about your mind every day.')]),
      ]),
 dict(slug='riddle-me-quick', name='Riddle Me Quick', handle='RiddleMeQuick', alt=['RiddleMeQuickHQ', 'QuickRiddlesDaily'],
      niche='entertainment', time='21:00', category='Entertainment',
      tagline='A quick riddle every day. Can you solve it before the answer?',
      desc="""Can you solve it before the answer appears?

Riddles, brain teasers and logic puzzles: quick, fun and good for the brain. Play along, then tell us your time in the comments.

New Short every day at 9:00 PM (IST).
Subscribe and keep your brain sharp.

Know a great riddle? Send it in the comments.""",
      keywords='riddles, brain teasers, puzzles, riddles with answers, logic puzzles, quiz, brain games, iq test, shorts, fun',
      banner='RIDDLE ME QUICK  |  Solve it before the answer!  |  New riddle daily 9 PM',
      logo='A white question mark inside a bright green speech bubble on a black circle.',
      colors='Black #111111, lime #A3E635, white',
      playlists=['Easy Riddles', 'Hard Riddles', 'Logic Puzzles'],
      hashtags=['#shorts', '#riddles', '#brainteaser'],
      scripts=[
       ('001-keys-no-locks', 'Riddle: keys but no locks', 'riddle, brain teaser, puzzle, riddles with answers', 'CAN YOU SOLVE IT?',
        'What has keys but cannot open locks? Answer at the end.',
        [('Can you solve it?', 'Here is your riddle. You have five seconds.'),
         ('What has keys but cannot open locks?', 'What has keys, but cannot open a single lock?'),
         ('5... 4... 3... 2... 1...', 'Five. Four. Three. Two. One.'),
         ('A piano!', 'The answer is: a piano!'),
         ('Did you get it?', 'Did you get it? Comment your answer and follow for a riddle every day.')]),
       ('002-footsteps', 'Riddle: the more you take', 'riddle, brain teaser, puzzle, riddles with answers', 'SOLVE IT IN 5s',
        'The more you take, the more you leave behind. What are they?',
        [('Can you solve it?', 'Here is your riddle. You have five seconds.'),
         ('The more you take, the more you leave behind', 'The more of them you take, the more you leave behind. What are they?'),
         ('5... 4... 3... 2... 1...', 'Five. Four. Three. Two. One.'),
         ('Footsteps!', 'The answer is: footsteps!'),
         ('Did you get it?', 'Did you get it? Follow for a riddle every day.')]),
       ('003-towel', 'Riddle: wetter while it dries', 'riddle, brain teaser, puzzle, riddles with answers', 'CAN YOU SOLVE IT?',
        'What gets wetter the more it dries? Answer at the end.',
        [('Can you solve it?', 'Here is your riddle. You have five seconds.'),
         ('What gets wetter the more it dries?', 'What gets wetter, the more it dries?'),
         ('5... 4... 3... 2... 1...', 'Five. Four. Three. Two. One.'),
         ('A towel!', 'The answer is: a towel!'),
         ('Did you get it?', 'Did you get it? Follow for a riddle every day.')]),
      ]),
]

