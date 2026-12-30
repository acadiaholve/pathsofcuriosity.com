"""What the Guest Bookshelf adds to each guest's books, podcasts and picks.

The items themselves (full title, publisher, link) live in guests_q1.py to guests_q4.py.
Here, per guest and full title:
  short   title for the cover and the card
  by      name printed on the cover
  art     for books: the line drawing on the cover, a name from bookshelf_art.py
  look    "book" (default), "podcast", "read" (article, blog, website, newsletter) or "video"
  why     why the guest picked it. Words inside quotation marks must be word for word from the
          transcript. If the guest gave no reason, leave it out.
  meta    the small line under the title, if the guest page's line would repeat the reason. "" hides it
  hard    True shows "For a challenge"
Every item in the guest files needs an entry here; the build stops if one is missing.
"""

# Four or five beginner-friendly choices for the "Start here" row: (guest slug, full title, short reason)
START = [
    ("daniel-whiteson", "We Have No Idea: A Guide to the Unknown Universe",
     "Full of cartoons. He wanted a physics book that was \u201creally accessible and understandable.\u201d"),
    ("jennifer-leonard", "Hard Fork",
     "\u201cIt\u2019s also very entertaining; the hosts are very funny.\u201d"),
    ("syon-bhanot", "The Big Short: Inside the Doomsday Machine",
     "\u201cHis stuff always reads like a thriller, even though it\u2019s nonfiction.\u201d"),
    ("shohini-ghose", "Quantum Computing Explained in 10 Minutes",
     "It\u2019s \u201cvery short, so it\u2019s a good place to start.\u201d"),
    ("clarence-okoh", "Race After Technology: Abolitionist Tools for the New Jim Code",
     "\u201cAbsolutely fantastic and a great read for understanding this issue.\u201d"),
]

# Items that are only on the bookshelf page
EXTRA = {
    "mayank-goel": [{"kind": "Podcasts", "title": "Podcasts made by young people", "meta": "You can start with ours",
                     "url": "episodes.html", "link": "See our episodes"}],
}
# Items on the guest page that are not really a pick
SKIP = {("alex-rosenblat", "alexrosenblat.com")}
# One line shown with the guest instead of a pick
NOTE = {
    "alex-rosenblat": "Want a pick made for you? Dr. Rosenblat offers to suggest reading that fits your interests. "
                      "<a href=\"https://alexrosenblat.com/\">Write to her through her website</a>.",
}

SHELF = {
 "erin-holve": {
  "Power and Progress: Our Thousand-Year Struggle Over Technology and Prosperity": {
      "short": "Power and Progress", "art": "diverge", "by": "Acemoglu & Johnson", "hard": True,
      "why": "\u201cThis was my summer reading, my beach reading, a couple of years ago.\u201d It\u2019s a thick one, about what societies did with each new technology."},
  "Read Write Own: Building the Next Era of the Internet": {
      "short": "Read Write Own", "art": "blocks", "by": "Dixon",
      "why": "She likes its ideas for how \u201cindividual creators can preserve the right to support and build their own ideas.\u201d"},
 },
 "mayank-goel": {
  "Podcasts made by young people": {"short": "Podcasts made by young people", "by": "", "look": "podcast",
      "why": "\u201cListening to young folks, young readers, and young content creators is very, very important.\u201d"},
 },
 "nathan-wessler": {
  "Free Future": {"short": "Free Future", "by": "ACLU", "look": "read", "why": "\u201cIt\u2019s really fascinating reading.\u201d"},
 },
 "veena-dubal": {
  "Labor Notes": {"short": "Labor Notes", "by": "", "look": "read",
      "why": "\u201cA wonderful resource for news about what\u2019s going on with law and organizing in the country.\u201d"},
  "The Dig": {"short": "The Dig", "by": "", "look": "podcast", "hard": True,
      "why": "\u201cA very academic, esoteric podcast, but it has a lot of really good information.\u201d"},
 },
 "ramesh-srinivasan": {
  "Whose Global Village? Rethinking How Technology Shapes Our World": {"short": "Whose Global Village?", "art": "globe", "by": "Srinivasan"},
  "After the Internet": {"short": "After the Internet", "art": "broken_link", "by": "Srinivasan & Fish"},
  "Beyond the Valley: How Innovators around the World Are Overcoming Inequality and Creating the Technologies of Tomorrow": {
      "short": "Beyond the Valley", "art": "ridges", "by": "Srinivasan"},
  "Utopias with Dr. Ramesh Srinivasan": {"short": "Utopias", "by": "", "look": "podcast",
      "why": "It\u2019s about how \u201cwe can move beyond cancel culture and conceive of new horizons and new possibilities.\u201d"},
 },
 "clarence-okoh": {
  "Race After Technology: Abolitionist Tools for the New Jim Code": {"short": "Race After Technology", "art": "bars", "by": "Benjamin",
      "why": "\u201cAbsolutely fantastic and a great read for understanding this issue.\u201d"},
  "Novels by Octavia E. Butler": {"short": "Octavia Butler\u2019s novels", "art": "sunrise", "by": "Butler",
      "why": "\u201cAnything that allows you to reclaim your imagination and expand the way you think about the future is what you want.\u201d"},
  "Novels by N.K. Jemisin": {"short": "N.K. Jemisin\u2019s novels", "art": "fault", "by": "Jemisin",
      "why": "Another way into Afrofuturism, which he calls \u201ca really cool thing to explore.\u201d"},
 },
 "jennifer-leonard": {
  "Co-Intelligence: Living and Working with AI": {"short": "Co-Intelligence", "art": "overlap", "by": "Mollick",
      "why": "\u201cIt\u2019s a great way to think about AI that isn\u2019t tool-specific.\u201d"},
  "The Artificial Intelligence Show": {"short": "The Artificial Intelligence Show", "by": "", "look": "podcast",
      "why": "The hosts are \u201creally great about updating you on the state of the art of the technology and what it means for work and careers.\u201d"},
  "Hard Fork": {"short": "Hard Fork", "by": "", "look": "podcast",
      "why": "\u201cIt\u2019s also very entertaining; the hosts are very funny.\u201d"},
  "AI and the Future of Law": {"short": "AI and the Future of Law", "by": "", "look": "podcast"},
 },
 "syon-bhanot": {
  "Scarcity: Why Having Too Little Means So Much": {"short": "Scarcity", "art": "scarce", "by": "Mullainathan & Shafir",
      "why": "\u201cReally great on the impact of scarcity on our decisions.\u201d"},
  "Sapiens: A Brief History of Humankind": {"short": "Sapiens", "art": "tree", "by": "Harari",
      "why": "\u201cAn amazingly interesting book about the history of our species.\u201d"},
  "Misbehaving: The Making of Behavioral Economics": {"short": "Misbehaving", "art": "stray", "by": "Thaler",
      "why": "\u201cA really entertaining read about his career.\u201d"},
  "The Big Short: Inside the Doomsday Machine": {"short": "The Big Short", "art": "fall", "by": "Lewis",
      "why": "\u201cHis stuff always reads like a thriller, even though it\u2019s nonfiction.\u201d"},
 },
 "aaron-klein": {
  "Peter Conti-Brown\u2019s Substack": {"short": "Peter Conti-Brown\u2019s Substack", "by": "", "look": "read", "meta": "",
      "why": "\u201cHe\u2019s a Wharton professor who writes on financial regulation.\u201d"},
  "Banking with Interest": {"short": "Banking with Interest", "by": "Blackwell", "look": "podcast",
      "why": "\u201cThat podcast and that Substack are where I would start.\u201d"},
 },
 "alex-rosenblat": {
  "Uberland: How Algorithms Are Rewriting the Rules of Work": {"short": "Uberland", "art": "route", "by": "Rosenblat"},
 },
 "jathan-sadowski": {
  "Too Smart: How Digital Capitalism Is Extracting Data, Controlling Our Lives, and Taking Over the World": {"short": "Too Smart", "art": "signal", "by": "Sadowski"},
  "The Mechanic and the Luddite: A Ruthless Criticism of Technology and Capitalism": {"short": "The Mechanic and the Luddite", "art": "gear", "by": "Sadowski"},
  "This Machine Kills": {"short": "This Machine Kills", "by": "", "look": "podcast",
      "why": "A weekly show about technology \u201cin its relationship to social power and financial value.\u201d"},
 },
 "kentaro-toyama": {
  "Geek Heresy: Rescuing Social Change from the Cult of Technology": {"short": "Geek Heresy", "art": "odd_one", "by": "Toyama"},
  "The Net Delusion: The Dark Side of Internet Freedom": {"short": "The Net Delusion", "art": "net", "by": "Morozov",
      "why": "He said Morozov\u2019s books \u201cgo into why technology doesn\u2019t save the world.\u201d He named the author, and we chose the title."},
  "To Save Everything, Click Here: The Folly of Technological Solutionism": {"short": "To Save Everything, Click Here", "art": "pointer", "by": "Morozov",
      "why": "He doesn\u2019t \u201cnecessarily agree with every detail,\u201d but thinks that \u201cthe more we understand about technology,\u201d the better. We chose this title too."},
 },
 "berkeley-dietvorst": {
  "Accepting Error to Make Less Error": {"short": "Accepting Error to Make Less Error", "by": "Einhorn, 1986", "look": "read", "hard": True,
      "why": "It asks: \u201cHow do we try to make good predictions in random domains?\u201d"},
  "The Robust Beauty of Improper Linear Models in Decision Making": {"short": "The Robust Beauty of Improper Linear Models", "by": "Dawes, 1979", "look": "read", "hard": True,
      "why": "\u201cIt was my favorite paper as a PhD student.\u201d"},
 },
 "daniel-whiteson": {
  "We Have No Idea: A Guide to the Unknown Universe": {"short": "We Have No Idea", "art": "slice", "by": "Cham & Whiteson"},
  "Frequently Asked Questions About the Universe": {"short": "Frequently Asked Questions About the Universe", "art": "stars", "by": "Cham & Whiteson"},
  "Do Aliens Speak Physics? And Other Questions about Science and the Nature of Reality": {"short": "Do Aliens Speak Physics?", "art": "ripples", "by": "Whiteson & Warner"},
  "Daniel and Kelly\u2019s Extraordinary Universe": {"short": "Daniel and Kelly\u2019s Extraordinary Universe", "by": "", "look": "podcast",
      "why": "\u201cWe talk about physics, biology, and the mysteries of the universe in a fun and accessible way.\u201d"},
  "Mindscape": {"short": "Mindscape", "by": "Carroll", "look": "podcast", "hard": True,
      "why": "\u201cThat one is a little more advanced. He\u2019s a very deep thinker, but he\u2019s a great explainer.\u201d"},
  "The Joy of Why": {"short": "The Joy of Why", "by": "Quanta", "look": "podcast",
      "why": "\u201cAn excellent science podcast and a lot of fun.\u201d"},
 },
 "artemis-spyrou": {
  "FRIB for the public": {"short": "FRIB for the public", "by": "", "look": "read",
      "why": "She said there is learning material \u201cfor students of all ages,\u201d including some about her own lab here."},
 },
 "michael-zevin": {
  "Astrobites": {"short": "Astrobites", "by": "", "look": "read",
      "why": "\u201cIt\u2019s a great way to hear about some of the new discoveries happening in the field beyond what\u2019s in the news.\u201d He used to write for it."},
  "A Short History of Nearly Everything": {"short": "A Short History of Nearly Everything", "art": "spiral", "by": "Bryson",
      "why": "He likes that \u201cit tells the personal story of how these discoveries are made.\u201d"},
 },
 "brian-oshea": {
  "Cosmos": {"short": "Cosmos", "art": "orbits", "by": "Sagan",
      "why": "The science is dated now, \u201cbut the way he thinks about science is incredibly relevant.\u201d He named the author, and we chose the title."},
  "The Elegant Universe": {"short": "The Elegant Universe", "art": "strings", "by": "Greene",
      "why": "\u201cBrian Greene has written some really good popular books.\u201d He named the author, and we chose the title."},
  "Space.com": {"short": "Space.com", "by": "", "look": "read", "why": "He said sites like this one \u201chave a lot of really good writing.\u201d"},
  "Astronomy.com": {"short": "Astronomy.com", "by": "", "look": "read", "why": "He named it along with Space.com for its \u201creally good writing.\u201d"},
 },
 "noah-kurinsky": {
  "The House of Wisdom: How Arabic Science Saved Ancient Knowledge and Gave Us the Renaissance": {"short": "The House of Wisdom", "art": "star_tiles", "by": "Al-Khalili",
      "why": "It has science that, \u201cif you\u2019re really motivated, you can go do in your backyard.\u201d"},
  "At the Edge of Time: Exploring the Mysteries of Our Universe\u2019s First Seconds": {"short": "At the Edge of Time", "art": "cone", "by": "Hooper",
      "why": "\u201cI\u2019ve enjoyed his books,\u201d he said of Dan Hooper, a former colleague. We chose the title."},
  "Cosmos": {"short": "Cosmos", "by": "", "look": "video",
      "why": "He still watches an episode on a bad week. \u201cThat show is still very inspiring for me.\u201d"},
 },
 "shohini-ghose": {
  "Her Space, Her Time: How Trailblazing Women Scientists Decoded the Hidden Universe": {"short": "Her Space, Her Time", "art": "constellation", "by": "Ghose",
      "why": "\u201cIt\u2019s really about revealing that secret history\u201d of women in physics."},
  "Quantum 101": {"short": "Quantum 101", "by": "", "look": "video", "why": "\u201cOne of my favorite series.\u201d"},
  "Quantum Computing Explained in 10 Minutes": {"short": "Quantum Computing Explained in 10 Minutes", "by": "Ghose", "look": "video",
      "why": "Her own TED Talk is \u201cvery short, so it\u2019s a good place to start.\u201d"},
  "IBM Quantum Learning": {"short": "IBM Quantum Learning", "by": "", "look": "read"},
 },
}
