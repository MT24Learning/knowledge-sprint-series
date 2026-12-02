"""The website's policy pages: how to use the series, privacy, terms of use and code of conduct.

Each page is a list of sections. A section body is a list of paragraphs (str), bullet lists (list) and
numbered lists ({"ol": [...]}). Text takes **bold**, *italic*, `code` and [links](url); {site}, {repo},
{zenodo}, {cc} and {email} are filled in by tools/pages.py. Change a page here and rebuild.
"""

UPDATED = "2026-12-02"

PAGES = [
    {
        "key": "guide",
        "path": "guide/",
        "title": "How to Use the Series",
        "heading": "How to use the series",
        "em": "use",
        "kicker": "Guide",
        "dek": "Where to find the series, how to study one sprint, and what you need to run its code. "
               "No account, no sign-up, no cost.",
        "sections": [
            ("What the series is", [
                "The Knowledge Sprint Series is a free, open learning path of 90 sprints in 27 phases, from engineering "
                "practice to the philosophy of science, statistics and machine learning. Each sprint is one portrait "
                "infographic: the core concepts, a figure with real numbers, commands to try, a mini project and a list "
                "of trusted sources. Each phase closes with a one-page summary.",
                "The series is an entry point, not a full course. The trusted sources on every sprint are where the "
                "real study continues.",
            ]),
            ("Where to find it", [
                [
                    "**This website.** Every published image is also written out as text, page by page, with a "
                    "[search]({site}search/) across all of it.",
                    "**GitHub.** The [repository]({repo}) holds every image at full resolution (2160 × 2700 pixels, "
                    "PNG), the runnable code of each phase and the SHA-256 checksum of every file.",
                    "**Zenodo.** Each completed phase is archived as one PDF with its own DOI in the "
                    "[MT24 Learning community]({zenodo}). These archived editions are permanent and citable.",
                ],
            ]),
            ("How to study one sprint", [
                {"ol": [
                    "Read the image, or its text page, from the top: the core concepts come first.",
                    "Read the figure. Its numbers are real, and the sprint lists where they come from.",
                    "Run the code under **Run it**. Each file ends with the output it should print, so you can "
                    "check the result yourself.",
                    "Build the mini project on your own.",
                    "Open the trusted sources to check any claim at its origin and to go further.",
                    "At the end of a phase, read its one-page summary and its checked result.",
                ]},
            ]),
            ("Download and reuse", [
                "Everything is published in open, non-proprietary formats: images in PNG (JPEG on this website), text in "
                "HTML, archived editions in PDF, and code in plain Python and shell files with a `requirements.txt`.",
                [
                    "One image: the **Full resolution** link under the image on its page.",
                    "One phase: its PDF on Zenodo, from the DOI on the phase page.",
                    "Everything at once: `git clone {repo}.git`",
                ],
                "Reuse follows the licences set out in the [Terms of Use]({site}terms/).",
            ]),
            ("Technical requirements", [
                [
                    "**To read:** any current web browser, on a phone, a tablet or a computer. No account, plug-in or "
                    "app is needed.",
                    "**To read offline:** clone the repository, or download the phase PDFs from Zenodo.",
                    "**To run the code:** Python 3, with the exact package versions pinned in each phase's "
                    "`requirements.txt`. The README in each phase's `code/` folder gives the steps and the Python "
                    "versions of the first run and of the check. A few sprints use shell commands and Git.",
                    "**Data:** where a sprint uses a public dataset, its code README names the source and gives the "
                    "file's SHA-256 digest. The data are downloaded from their source; they are not stored in the "
                    "repository.",
                ],
            ]),
            ("Accessibility", [
                "The text of every image is written out on its page, so it can be read by a screen reader, enlarged, "
                "translated or searched.",
            ]),
            ("Questions and corrections", [
                "Write to {email}, or open an issue on [GitHub]({repo}/issues). How errors are handled is set out in "
                "the [Terms of Use]({site}terms/#errors-and-corrections).",
            ]),
        ],
    },
    {
        "key": "privacy",
        "path": "privacy/",
        "title": "Privacy Policy",
        "heading": "Privacy policy",
        "em": "Privacy",
        "kicker": "Privacy",
        "dek": "This website collects no personal data. It sets no cookies, runs no analytics or advertising, "
               "and asks for no account.",
        "sections": [
            ("Who is responsible", [
                "The Knowledge Sprint Series is published by Mohammed Tahri (MT24), an independent researcher based in "
                "Morocco. For any question about privacy, write to {email}.",
            ]),
            ("What this website collects", [
                "Nothing. The site is a set of static pages. It uses no cookies, no analytics, no advertising, no "
                "tracking pixels and no embedded content from other sites: its fonts, icons and scripts are all served "
                "from the site itself.",
                "The search runs entirely in your browser. Nothing you type leaves the page.",
            ]),
            ("Hosting", [
                "The site is hosted on GitHub Pages. GitHub logs the IP address of every visitor to a GitHub Pages site "
                "for security purposes, whether or not the visitor is signed in to GitHub. The author has no access to "
                "these logs. GitHub describes how it handles them in the "
                "[GitHub General Privacy Statement](https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement).",
            ]),
            ("Email", [
                "If you write to {email}, your address and your message are used only to reply to you. They are not "
                "shared, sold or added to any mailing list. The mailbox is provided by Google (Gmail). You may ask at any "
                "time for your messages to be deleted.",
            ]),
            ("Links to other sites", [
                "The site links to GitHub, Zenodo, ORCID, DOI pages, the cited works and social networks. Each of those "
                "sites has its own privacy policy, which applies once you follow a link.",
            ]),
            ("Children", [
                "The series can be read by anyone. Since the site collects no personal data, it collects none from "
                "children.",
            ]),
            ("Applicable law", [
                "The series is published from Morocco and follows Law No. 09-08 on the protection of individuals with "
                "regard to the processing of personal data. For visitors in the European Union, the site meets the "
                "General Data Protection Regulation (GDPR) by collecting no personal data; the rights it gives you, "
                "such as access and deletion, apply to any email you send.",
            ]),
            ("Changes", [
                "If this policy changes, the new version is published on this page with its date.",
            ]),
        ],
    },
    {
        "key": "terms",
        "path": "terms/",
        "title": "Terms of Use",
        "heading": "Terms of use",
        "em": "use",
        "kicker": "Terms",
        "dek": "The series is free to read, share and adapt for non-commercial purposes. These terms say who owns it, "
               "how it is made, how errors are corrected and what the licences allow.",
        "sections": [
            ("Ownership", [
                "The images and texts of the Knowledge Sprint Series are © 2026 Mohammed Tahri (MT24), their sole "
                "author and copyright holder.",
                "The name MT24 and the MT²⁴ logo identify the series and its author. The licences below cover the "
                "content, not the name or the logo, and reusing the content does not imply the author's endorsement.",
            ]),
            ("Licences", [
                [
                    "**Images and texts:** [Creative Commons Attribution-NonCommercial-ShareAlike 4.0]({cc}) "
                    "(CC BY-NC-SA 4.0). You may share and adapt them for non-commercial purposes, with attribution and "
                    "under the same licence.",
                    "**Sprint code:** the [MIT License]({repo}/blob/main/LICENSE-CODE). You may reuse it in any "
                    "project, including commercial ones, as long as the copyright and licence notice stay with it.",
                    "**Fonts and icons:** the SIL Open Font License ([font licences]({site}fonts/OFL.txt)) and the "
                    "MIT License ([icon licence]({site}licenses/bootstrap-icons.txt)).",
                    "**Cited works** belong to their authors. Each one is linked to its own record.",
                ],
            ]),
            ("How to credit", [
                "Name the author, link the source and state the licence. For a phase, cite its archived edition, as "
                "given on each phase page, for example:",
                "Tahri, M. (2026). MT24 Learning — Knowledge Sprint Series, Phase 15: Structured Claims & Ground Truth "
                "(Version 1.0) [Educational resource]. Zenodo. "
                "[https://doi.org/10.5281/zenodo.24387974](https://doi.org/10.5281/zenodo.24387974)",
            ]),
            ("How the series is made", [
                "The series is made with the help of AI tools. The author chooses the path and every topic, and directs "
                "the writing and design of each sprint with Anthropic's Claude. The author then checks every claim, "
                "number and source against the primary sources, runs the code, and approves each image before it is "
                "published. Posts on social networks are labelled as made with AI.",
                "Responsibility for the content, and for any error in it, rests with the author.",
            ]),
            ("Review and publication", [
                "Only the author publishes on this website, in the repository and in the Zenodo archive. There are no "
                "user accounts, comments or uploads. Every source is linked to its original record, so that any claim "
                "can be checked. A phase is archived on Zenodo only after all of its images have been published.",
            ]),
            ("Errors and corrections", [
                "If you find an error, write to {email} or open an issue on [GitHub]({repo}/issues). A confirmed error "
                "is corrected on the website. An archived edition on Zenodo stays as published; a correction to it is "
                "issued as a new version, with its own DOI.",
            ]),
            ("No warranty", [
                "The series is provided for learning, as is, without warranty of any kind. It is not professional, "
                "legal, medical or financial advice. Code is run at your own risk; the MIT License sets out its terms in "
                "full.",
            ]),
            ("Conduct", [
                "Every exchange about the series follows the [Code of Conduct]({site}code-of-conduct/).",
            ]),
            ("Changes", [
                "If these terms change, the new version is published on this page with its date.",
            ]),
        ],
    },
    {
        "key": "code-of-conduct",
        "path": "code-of-conduct/",
        "title": "Code of Conduct",
        "heading": "Code of conduct",
        "em": "conduct",
        "kicker": "Conduct",
        "dek": "A short set of rules for every exchange about the series: by email, in the GitHub repository and in "
               "replies on social networks.",
        "sections": [
            ("Scope", [
                "This code applies to anyone who takes part in an exchange about the series: issues and discussions in "
                "the [GitHub repository]({repo}), email to {email}, and replies to the series on social networks.",
            ]),
            ("What is expected", [
                [
                    "Be respectful, and assume good faith.",
                    "Criticise ideas, claims and code, not people.",
                    "Back a correction with a source, as the series does.",
                    "Respect privacy: do not share anyone's personal information.",
                ],
            ]),
            ("What is not accepted", [
                [
                    "Harassment, threats or intimidation, in public or in private.",
                    "Insults, slurs or demeaning remarks about anyone's identity, origin, religion, gender, age, "
                    "disability or appearance.",
                    "Sexual content or advances.",
                    "Sharing someone's private information without their consent.",
                    "Spam, advertising and repeated off-topic posts.",
                ],
            ]),
            ("Reporting", [
                "Report a problem to {email}. Reports are read by the author and kept confidential.",
            ]),
            ("Enforcement", [
                "Depending on the case, the author may ask for a change, hide or remove a comment, or block a person "
                "from the repository and the series' accounts.",
            ]),
        ],
    },
]
