"""Two pages about AI itself: ai-words.html (AI words in plain English) and ai-for-school.html (using AI for schoolwork and still learning).
Listed in visitor_pages.py. Printouts: python3 tools/guest-pages/visitor_pages.py .
Quotes are checked word for word. The studies in STUDIES go out of date: the monthly check looks for newer ones, then moves CHECKED.
"""
import html, sys
import guest_quotes
from careers import guess_block
e = html.escape
CHECKED = "January 2, 2027"

# word, meaning, guest, their sentence
WORDS = [("How it works", [
 ("Algorithm", "A set of steps a computer follows to get an answer.", "aaron-klein", "Aaron Klein", "The FICO algorithm puts it all together in a big, mysterious black box and spits out a number, if it can."),
 ("Machine learning", "Building a program by showing it lots of examples, instead of writing every rule.", "mayank-goel", "Dr. Mayank Goel", "For example, a lot of advances in machine learning are built on data sets that communities have collected together."),
 ("Model", "The program you end up with after it learns from examples. You give it something new, and it makes a prediction or an answer.", "shohini-ghose", "Dr. Shohini Ghose", "I don\u2019t think a machine learning model would say, just from measuring everything, \u201cYes, there\u2019s such a thing called a planet, which exerts a force.\u201d"),
 ("Training data", "The examples a model learns from.", "maura-grossman", "Dr. Maura Grossman", "To build such a tool, you need a really good data set that has both real and fake material."),
 ("Neural network", "A kind of machine learning made of many small connected steps, loosely inspired by brain cells.", "michael-zevin", "Dr. Michael Zevin", "It uses machine learning algorithms called neural networks to do a very quick classification of all the glitches coming through it."),
 ("Generative AI", "AI that makes something new, such as text, pictures, music or code.", "ramesh-srinivasan", "Dr. Ramesh Srinivasan", "The environmental issues tied to generative AI are really not discussed, and environmental issues are affordability issues."),
 ("Large language model (LLM)", "Generative AI that learned from a huge amount of writing and builds its answer one small piece at a time. ChatGPT, Claude and Gemini run on these.", "erin-holve", "Dr. Erin Holve", "Artificial intelligence, and particularly large language models, are just the latest set of tools we use."),
 ("Prompt", "What you type or say to an AI tool.", "kentaro-toyama", "Dr. Kentaro Toyama", "You can prompt AI to respond in a particular way or to have a particular attitude, which you usually can\u2019t do with people."),
 ("Token", "A small piece of text, often part of a word. AI companies count tokens to set a limit or a price.", "jathan-sadowski", "Dr. Jathan Sadowski", "You have to buy tokens to use ChatGPT or Claude."),
 ("AI agent", "AI that takes several steps by itself to reach a goal, such as writing some code, testing it and fixing it.", "brian-oshea", "Dr. Brian O\u2019Shea", "It turns out to be fairly labor-intensive to monitor what the agents are doing and make sure they\u2019re doing it correctly."),
]), ("What can go wrong", [
 ("Hallucination", "When AI states something false as if it were true, such as quoting a book that doesn\u2019t exist.", "natalie-pageler", "Dr. Natalie Pageler", "We know about hallucinations, where the systems sometimes make up facts, and again, that\u2019s based on the technology underlying those systems."),
 ("Bias", "When results are unfair to some groups, often because the examples were.", "clarence-okoh", "Clarence Okoh", "We see these biased outcomes repeat themselves over and over again."),
 ("Automation bias", "Going along with the computer, even when you have a good reason to doubt it.", "natalie-pageler", "Dr. Natalie Pageler", "So even though I would\u2019ve done something else, the computer must be right."),
 ("False positive", "An alarm for something that isn\u2019t there. A miss is called a false negative.", "clarence-okoh", "Clarence Okoh", "What ends up happening is that you get a whole bunch of errors: false positives, false negatives, and so on."),
 ("Black box", "A system that gives you an answer without showing how it got there.", "veena-dubal", "Dr. Veena Dubal", "Again, it\u2019s not clear that this is precisely what they\u2019re doing, because everything happens behind a black box, and how our wages are determined is unknowable to us."),
 ("Deepfake", "A fake photo, video or voice made with AI to look or sound like a real person.", "maura-grossman", "Dr. Maura Grossman", "I certainly wouldn\u2019t have known what a deepfake was, because deepfakes didn\u2019t come into being until about 2017."),
]), ("Out in the world", [
 ("Prediction", "A model\u2019s best guess, based on patterns in the past. It can be about the future, or just about the next word.", "berkeley-dietvorst", "Dr. Berkeley Dietvorst", "But it\u2019s really important to remember that a prediction is just part of a decision."),
 ("Facial recognition", "Software that compares a face in a picture with a collection of other faces.", "nathan-wessler", "Nathan Wessler", "Face recognition technology is a form of algorithm, sometimes called an AI algorithm, although it\u2019s hard to know what \u201cAI\u201d really means in any of these contexts."),
 ("Nudge", "A small change in how choices are set up that steers what you pick.", "syon-bhanot", "Dr. Syon Bhanot", "Long story short, the basic definition of a nudge is manipulating the choice environment."),
 ("Audit", "Testing an AI system to see how it behaves and whether it treats people fairly.", "ramesh-srinivasan", "Dr. Ramesh Srinivasan", "We, the stakeholders, should have power over designing these technologies in lots of ways, and we should be able to audit them."),
 ("Data center", "A building full of computers that store data and run AI. It uses a lot of electricity.", "ramesh-srinivasan", "Dr. Ramesh Srinivasan", "People need to understand that we are competing with data centers on our utility costs."),
])]
COUNT = sum(len(w) for _, w in WORDS)
# topic, what happened, right word, two others, why
WHICH = [
 ("At the library", "An AI report quotes a book from 2019. The library can\u2019t find it, and neither can the author it names.", "Hallucination", "Deepfake", "Bias", "The AI made up a source and stated it as fact. Look up every source yourself."),
 ("At the hospital", "A nurse thinks a dose looks wrong, but gives it because the computer says so.", "Automation bias", "False positive", "Black box", "The mistake is in how much the person trusts the computer, even with a good reason to doubt it."),
 ("At the store", "A camera system warns that a shopper is someone who was banned. It\u2019s a different person.", "False positive", "Automation bias", "Hallucination", "It raised an alarm about something that wasn\u2019t there. If staff act on it without looking, that\u2019s automation bias too."),
 ("At the bank", "A computer turns down a loan. Nobody who works there can find out why.", "Black box", "Bias", "Audit", "You can see the answer but not how it was reached. Whether it was also unfair takes an audit to find out."),
 ("At the office", "A hiring tool learned from ten years of past hires, nearly all from two colleges. It keeps choosing those two.", "Bias", "Nudge", "Automation bias", "The examples were lopsided, so the results are too. Nobody has to intend it."),
 ("On your phone", "An app turns on \u201cshare my location\u201d for you. You can switch it off in the settings.", "Nudge", "Prediction", "Algorithm", "You can still choose, but the app set up the choice so that most people never change it."),
]

def _say(slug, name, q):
    guest_quotes.said(slug, q, f"[{name}]")  # stops the build if the words aren\u2019t in the transcript
    url, at = guest_quotes.link(slug, q)
    fam = "*" if slug in ("erin-holve", "christopher-longhurst") else ""
    return f'<p class="w-say">\u201c{"\u2026" if q[0].islower() else ""}{e(q, quote=False).replace("\u201c", "\u2018").replace("\u201d", "\u2019")}\u201d <span><a href="guests/{slug}.html">{e(name)}</a>{fam} <a class="hear" href="{url}"><span class="sr-only">Watch {e(name)} say it, at </span>{at}</a></span></p>'

def words_page(hero, pdf_link):
    blocks = "".join(f'''<section class="wide" aria-labelledby="g-{i}"><h2 id="g-{i}">{t}</h2><dl class="w-list">{"".join(f"<div><dt>{e(w)}</dt><dd><p>{m}</p>{_say(s, n, q)}</dd></div>" for w, m, s, n, q in ws)}</dl></section>''' for i, (t, ws) in enumerate(WORDS))
    quiz = guess_block([(t, q, a, b, c, why, "", "") for t, q, a, b, c, why in WHICH], "Read what happened, then pick the word that fits best.", "")
    return f'''<main id="main" class="v">
{hero("For students and teachers", "AI words in plain English", f"{COUNT} words you\u2019ll hear, what each one means, and a guest who used it.", "abc")}
{blocks}
<section class="wide tint" aria-labelledby="which"><h2 id="which">Which word is it?</h2>{quiz}</section>
<section aria-labelledby="class"><h2 id="class">Use it in class</h2><p>Hand out the word list before an episode. Students tick each word they hear and add one of their own.</p>{pdf_link("AI_Words_low-ink.pdf", "Print the word list and quiz (PDF, 2 pages)")}</section>
<section aria-labelledby="next"><h2 id="next">Keep going</h2><ul class="v-list"><li><a href="ai-for-school.html">Use AI for schoolwork, and still learn</a></li><li><a href="topic-finder.html#questions">Big questions, answered by our guests</a></li><li><a href="games.html">Games: do a small part of a real job</a></li></ul>
<p class="v-note">* Erin Holve is our aunt. Every other guest on this page came through outreach.</p></section>
</div></main>'''

def words_print():
    rows = lambda ws: "".join(f"<tr><td style=\"width:.3in\">\u25a1</td><td style=\"width:1.75in\"><strong>{e(w)}</strong></td><td>{m}</td></tr>" for w, m, *_ in ws)
    import hashlib
    order = lambda a, b, c, q: " \u00a0 \u25cb ".join(sorted((a, b, c), key=lambda o: hashlib.md5((q + o).encode()).hexdigest()))
    qs = "".join(f"<li style=\"margin-top:9pt\">{q}<br/>\u25cb {order(a, b, c, q)}</li>" for _, q, a, b, c, _ in WHICH)
    return f'''<h1>AI words in plain English</h1><p class="sub">Tick each word you hear in an episode, in the news or in class.</p>
<table style="font-size:9.6pt;line-height:1.22"><tbody>{"".join(f'<tr><th colspan="3" style="padding-top:5pt">{t}</th></tr>{rows(ws)}' for t, ws in WORDS)}</tbody></table>
<p style="margin-top:5pt">My word: <span class="ln" style="width:1.6in"></span> It means: <span class="ln" style="width:3.5in"></span></p>
<h1 class="new">Which word is it?</h1><p class="sub">Pick the word that fits best. Then tell a partner why the other two don\u2019t.</p><ol>{qs}</ol>
<h2>Your turn</h2><p>Write a short scene for one of the words, without using the word. Trade with a partner and guess.</p><span class="ln full"></span><span class="ln full"></span><span class="ln full"></span>
<p style="font-size:9pt;margin-top:12pt"><strong>Answers:</strong> {" ".join(f"{i}. {a}." for i, (_, _, a, *_) in enumerate(WHICH, 1))}</p>'''

# ---------- ai-for-school.html ----------
STUDIES = [
 ("Tutor or writer", "In a 2026 experiment, university students studied a new topic with AI, then wrote about it a week later without AI. Who still had an edge?", "Those who\u2019d used AI as a tutor", "Those who\u2019d had AI write for them", "Nobody in either of the groups", "The gains lasted for students who had AI explain things. They faded for students who had AI do the writing.", "IZA Institute of Labor Economics, 2026", "https://docs.iza.org/dp18792.pdf"),
 ("When it\u2019s gone", "People solved 12 math problems with an AI\u2019s help. Then it was taken away. How did they do on the next ones?", "They gave up sooner", "They took more care", "They kept the same pace", "They skipped more and got fewer right than people who\u2019d never had the AI. Practicing alone keeps you going when it\u2019s hard.", "Conference on Language Modeling, 2026", "https://arxiv.org/abs/2604.04721"),
 ("Sources", "Researchers asked ChatGPT-5 for medical sources and checked all 2,736. How many had every detail right?", "About half", "Nearly all", "Only a few", "It got 49% completely right, and 7% were made up. Open each source before you use it.", "Study of ChatGPT-5\u2019s citations, 2026", "https://pmc.ncbi.nlm.nih.gov/articles/PMC13525731/"),
]
RULES = [("1", "Know the rule", "Ask your teacher what\u2019s allowed for this assignment. It can change from class to class. Check the tool\u2019s age rule too."),
 ("2", "Try it first", "Give it ten minutes on your own, even if you get stuck. Then you know exactly what to ask."),
 ("3", "Ask for help, not the answer", "A hint, a question or an example keeps the thinking with you."),
 ("4", "Check what it says", "Look up facts, dates and quotes somewhere else. Open every source."),
 ("5", "Say what you used", "Tell your teacher the tool and what it did. Save your chat and your drafts.")]
ASKS = [("Stuck on a problem", "I\u2019m stuck on this problem. Don\u2019t solve it. Ask me one question at a time until I can."),
 ("Studying for a test", "Quiz me on these notes, one question at a time. Tell me what I missed and where to look."),
 ("Fixing a draft", "Here\u2019s my paragraph. Which sentence is hardest to follow, and why? Don\u2019t rewrite it."),
 ("Testing an argument", "Here\u2019s my argument. What would someone who disagrees say? I\u2019ll write the reply myself."),
 ("Reading something hard", "Explain this in simpler words. Then ask me two questions to check that I understood."),
 ("Learning more", "What\u2019s a good book or article I could read about this, and what should I look for in it?")]
KEEP = ["Your full name, address, phone number or school", "Passwords, grades or health information", "Photos of you or anyone else", "Anything a friend told you in private"]

def school_page(hero, pdf_link):
    return f'''<main id="main" class="v mint">
{hero("For students", "Use AI for schoolwork, and still learn", "Five habits, six things to ask, and what studies have found so far.", "think")}
<section class="wide" aria-labelledby="guess"><h2 id="guess">What do the studies say?</h2>{guess_block(STUDIES, "Guess first, then see what researchers found.", CHECKED)}</section>
<section class="wide" aria-labelledby="five"><h2 id="five">Five good habits</h2><ol class="v-plan">{"".join(f'<li><span class="m">{n}</span><h3>{t}</h3><p>{d}</p></li>' for n, t, d in RULES)}</ol></section>
<section class="wide tint" aria-labelledby="ask"><h2 id="ask">Six things to ask that keep you thinking</h2><ul class="w-asks">{"".join(f'<li><h3>{t}</h3><p>{q}</p></li>' for t, q in ASKS)}</ul></section>
<section aria-labelledby="keep"><h2 id="keep">Leave these out of a chat</h2><ul class="v-list">{"".join(f"<li>{k}</li>" for k in KEEP)}</ul><p class="v-print">If a chat upsets or worries you, show an adult you trust.</p></section>
<section aria-labelledby="cite"><h2 id="cite">How to credit AI</h2><p>If your teacher allows it, a note like this works: \u201cI used [tool] on [date] to quiz me on my notes. The writing is mine.\u201d</p><p class="v-links"><a href="https://style.mla.org/citing-generative-ai-updated-revised/">MLA style</a> <a href="https://apastyle.apa.org/blog/how-to-cite-chatgpt">APA style</a></p></section>
<section class="wide" aria-labelledby="heard"><h2 id="heard">What our guests say</h2>{guest_quotes.said("maura-grossman", "I see lots of my students using AI to answer the questions, and they stop learning themselves. That you can\u2019t do. You\u2019ve got to learn enough to know how it can help you and where you can use it.", "[Dr. Maura Grossman], computer scientist and lawyer")}
{guest_quotes.said("veena-dubal", "Writing is itself a process that helps you think critically", "[Dr. Veena Dubal], law professor")}
{guest_quotes.said("noah-kurinsky", "Ask good questions, and then follow up with, \u201cWhat is a good book or article I could read to learn more about this?\u201d", "[Dr. Noah Kurinsky], physicist")}</section>
<section class="wide" aria-labelledby="print"><h2 id="print">Put it on the wall</h2>{pdf_link("Using_AI_for_Schoolwork_low-ink.pdf", "Print the one-page version (PDF)")}<p><a href="ai-words.html">AI words in plain English</a></p></section>
</div></main>'''

def school_print():
    return f'''<h1>Use AI for schoolwork, and still learn</h1><p class="sub">Your teacher\u2019s rules come first.</p>
<h2>Five good habits</h2><ol>{"".join(f"<li><strong>{t}.</strong> {d}</li>" for _, t, d in RULES)}</ol>
<h2>Six things to ask that keep you thinking</h2><table><tbody>{"".join(f"<tr><th scope=\"row\" style=\"width:1.8in\">{t}</th><td>{q}</td></tr>" for t, q in ASKS)}</tbody></table>
<h2>Leave these out of a chat</h2><p>{"; ".join(k[0].lower() + k[1:] if i else k for i, k in enumerate(KEEP))}.</p>
<h2>How I\u2019ll use it this week</h2><span class="ln full"></span>'''
