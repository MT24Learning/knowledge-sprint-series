"""MT24 Lab: the animated episodes of the series, shown at docs/lab/ by tools/lab.py.

Each episode is produced in the MT24Learning/mt24-lab repository; its video, cover and dialogue are copied
here when it is published. Media sources live in assets/lab/. An episode with "premiere" in the future and
no "video" is shown as coming; "posts" holds the episode on each platform once it is public.
"""

HANDLE = "@mt24.learning"
ACCOUNTS = [
    ("TikTok", "https://www.tiktok.com/@mt24.learning"),
    ("Instagram", "https://www.instagram.com/mt24.learning/"),
    ("Facebook", "https://www.facebook.com/mt24.Learning"),
]

EPISODES = [
    {'n': 0,
     'title': 'Meet the Cast',
     'scope': 'Series intro',
     'phase': None,
     'seconds': 32,
     'premiere': '2026-12-16',
     'video': 'episode-00.mp4',
     'cover': 'episode-00-cover.png',
     'line': 'MT24 researches how science tests its claims and builds AI tools for it. Anatropē, the co-host, '
             'overturns claims, especially his.',
     'myth': None,
     'posts': {'TikTok': 'https://www.tiktok.com/@mt24.learning/video/7719875138140785921',
               'Instagram': 'https://www.instagram.com/reel/DhAmMULRK0H/',
               'Facebook': 'https://www.facebook.com/share/r/1ccBc8GJKt/'},
     'dialogue': [('mt',
                   "Hi! I'm MT24. I research how science tests its claims, and I build AI tools for it.",
                   'مرحبًا! أنا MT24، أبحث في كيف يختبر العلم ادعاءاته، وأبني لذلك أدوات ذكاء اصطناعي.'),
                  ('cl', "And I'm Anatropē.", 'وأنا Anatropē.'),
                  ('mt', 'Ana-trope?', 'أنا-تروب؟'),
                  ('cl',
                   'A-na-tro-PĒ. Greek for “overturning”. I overturn claims.',
                   'أَ-نا-ترو-بي. كلمة يونانية تعني «القلب رأسًا على عقب»، وأنا أقلب الادعاءات.'),
                  ('mt', 'Even mine?', 'حتى ادعاءاتي؟'),
                  ('cl', 'Especially yours.', 'خصوصًا ادعاءاتك.'),
                  ('mt', '90 sprints. 27 phases. One episode per phase.', '90 جولة، 27 مرحلة، وحلقة لكل مرحلة.'),
                  ('cl', 'And every claim can be checked.', 'وكل ادعاء قابل للفحص.'),
                  ('mt',
                   'Follow @mt24.learning. Phase 1 is next!',
                   'تابعونا على \u200e@mt24.learning — المرحلة الأولى قادمة!')]},
    {'n': 1,
     'title': 'Engineering Foundations',
     'scope': 'Phase 1 · Sprints 1–3',
     'phase': 1,
     'seconds': 72,
     'premiere': '2026-12-17',
     'video': 'episode-01.mp4',
     'cover': 'episode-01-cover.png',
     'line': 'Git stores snapshots, one typo changes 39 of 40 hash characters, the private key never leaves your '
             'machine, and CI checks everything again, even at 3 a.m.',
     'myth': 'Git already uses SHA-256. Not yet: SHA-1 is still the default, and SHA-256 is opt-in.',
     'posts': {'TikTok': 'https://www.tiktok.com/@mt24.learning/video/7720213013982219540',
               'Instagram': 'https://www.instagram.com/reel/DhC8wnqxnKX/',
               'Facebook': 'https://www.facebook.com/share/r/1AU4JDJdrb/'},
     'dialogue': [('mt', 'Phase 1. Where do we even start?', 'المرحلة الأولى. من أين نبدأ أصلًا؟'),
                  ('cl',
                   'Before we change the world, we learn to save our work.',
                   'قبل أن نغيّر العالم، نتعلّم كيف نحفظ عملنا.'),
                  ('cl',
                   "Git doesn't store changes. It stores snapshots.",
                   'Git لا يخزّن التغييرات، بل يخزّن لقطات كاملة.'),
                  ('mt', 'So every commit is a photo of my project?', 'يعني كل commit صورة لمشروعي؟'),
                  ('cl', 'Exactly. Even the ugly ones.', 'بالضبط. حتى الصور القبيحة.'),
                  ('cl', 'Same input, same fingerprint. Now watch.', 'المُدخل نفسه يعطي البصمة نفسها. والآن انظر.'),
                  ('mt', 'One typo and 39 of 40 characters changed?!', 'خطأ في حرف واحد، فتغيّرت 39 خانة من 40؟!'),
                  ('cl', "That's integrity. Git notices everything.", 'هذه هي سلامة البيانات. Git يلاحظ كل شيء.'),
                  ('mt', 'And Git already uses SHA-256, right?', 'وGit يستعمل SHA-256 من الآن، صحيح؟'),
                  ('cl',
                   'Not yet. SHA-1 is the default; SHA-256 is opt-in until Git 3.0.',
                   'ليس بعد. SHA-1 هو الافتراضي، وSHA-256 اختياري حتى Git 3.0.'),
                  ('cl',
                   'SSH keys: only the .pub goes to GitHub. The private key never leaves.',
                   'مفاتيح SSH: الملف \u200e.pub وحده يذهب إلى GitHub، والمفتاح الخاص لا يغادر جهازك.'),
                  ('mt', 'So the private key is... private?', 'يعني المفتاح الخاص... خاص؟'),
                  ('cl', "That's literally why it's called that.", 'ولهذا بالضبط سُمّي كذلك.'),
                  ('mt', 'My code is perfect. Who needs gates?', 'كودي مثالي. من يحتاج إلى بوابات؟'),
                  ('cl', 'Claim detected. The linter disagrees.', 'رُصد ادعاء. والمدقّق لا يوافقك.'),
                  ('mt', 'Fine, fixed. But CI checks it all again?', 'حسنًا، أصلحته. لكن CI يفحص كل شيء من جديد؟'),
                  ('cl', 'Every gate, every push. Even at 3\xa0a.m.', 'كل بوابة، مع كل دفع. حتى في الثالثة فجرًا.'),
                  ('mt', 'Phase 1: done. See you in Phase 2!', 'انتهت المرحلة الأولى. نلتقي في المرحلة الثانية!'),
                  ('cl', 'And check everything we said.', 'وتحقّق من كل ما قلناه.')]},
]

# The episode being made next (shown as "in production"); None when there is none.
NEXT = {"n": 2, "title": "Foundations of Knowledge", "scope": "Phase 2 · Sprints 4–7", "phase": 2}
