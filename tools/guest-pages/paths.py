# Path Finder "From college to today" trail for every guest (Acadia, Dec 22, 2026).
# Each stop: (kind, tag, headline, line)
#   kind: "studied" (cap icon), "job" (briefcase), "moment" (spark), "today" (flag, last stop)
#   tag: small label on the right (Spark, Fork, Turn, Leap) or ""
#   line: short "why" line, may be "". **text** is shown in bold: one or two surprising things per guest.
# Use only degrees and jobs from the episode transcript or an official bio. Leave out anything unconfirmed
# and put it on the guest's question list instead. Quotes inside lines are verbatim from the transcripts.
# "about": 1 to 2 sentences for the guest page that don't repeat the intro or the Path Finder.
# "site": the guest's own official page, checked Dec 22, 2026.

P = {
"christopher-longhurst": dict(
 stops=[
  ("studied", "", "BS in molecular biology, UCSD", ""),
  ("studied", "Spark", "MD, UC Davis", "Wanted to \u201cmarry\u201d computers and medicine."),
  ("studied", "Turn", "MS in medical informatics, UC Davis", "**Paused medical school** to earn it."),
  ("job", "", "Pediatrician and tech leader, Stanford", ""),
  ("job", "Leap", "UC San Diego Health", "Helped design a **mission control center**."),
  ("today", "", "CEO, Seattle Children\u2019s Hospital", "Using data and AI to make care better for kids."),
 ],
 about="He is an elected fellow of the American College of Medical Informatics. His master\u2019s thesis used AI to help diagnose heart murmurs in children.",
 site=("https://www.seattlechildrens.org/directory/christopher-longhurst/", "His Seattle Children\u2019s page")),
"julia-adler-milstein": dict(
 stops=[
  ("studied", "Spark", "AB in human biology, Stanford", ""),
  ("job", "Fork", "Health care consultant, Accenture", ""),
  ("job", "Turn", "Research job at a big health system", "\u201cOh, I **really love research**.\u201d"),
  ("studied", "", "PhD in health policy, Harvard", "No program fit her topic, so she **forged her own path**."),
  ("job", "", "Professor, University of Michigan", ""),
  ("today", "", "Chief of clinical informatics, UCSF", "Studies how AI changes doctors\u2019 work."),
 ],
 about="She has more than 250 peer-reviewed publications that have shaped federal and state health policy, especially around AI. She was elected to the National Academy of Medicine in 2019, one of its youngest members.",
 site=("https://profiles.ucsf.edu/julia.adler-milstein", "Her UCSF profile")),
"gabriel-wardi": dict(
 stops=[
  ("studied", "Spark", "BS in biomedical engineering, Georgia Tech", "Felt it **wasn’t his calling**. A lab mate suggested medicine."),
  ("job", "Fork", "Emergency room volunteer, Atlanta", ""),
  ("studied", "", "MD and MPH, in Atlanta", ""),
  ("job", "", "Emergency medicine resident, UC San Diego", ""),
  ("studied", "Leap", "Critical care fellowship, UC San Diego", "The **first graduate** of its joint program."),
  ("today", "", "Chief of ER critical care, UC San Diego", "Uses AI to catch sepsis early."),
 ],
 about="He is the medical director for hospital sepsis at UC San Diego Health. His research focuses on sepsis, cardiac arrest and putting new prediction tools to work safely in acute care.",
 site=("https://emergencymed.ucsd.edu/research/wardi-lab/index.html", "The Wardi Lab at UC San Diego")),
"natalie-pageler": dict(
 stops=[
  ("studied", "Fork", "BS in engineering physics, University of Arizona", "An **engineer first**."),
  ("studied", "", "MD, Stanford", "\u201cI didn\u2019t think those two aligned.\u201d"),
  ("job", "Turn", "Children\u2019s ICU doctor in training", "A new records system **got her hooked**."),
  ("studied", "", "MEd in medical education, University of Cincinnati", ""),
  ("job", "Leap", "Informatics leader, Stanford", ""),
  ("today", "", "Chief information officer, Seattle Children\u2019s", "Shaping safe AI for kids."),
 ],
 about="She is board certified in pediatrics, pediatric critical care and clinical informatics. Her work focuses on safe, ethical and meaningful uses of AI for children and families.",
 site=("https://www.seattlechildrens.org/media/press-releases/new-chief-information-officer/", "Seattle Children\u2019s news release")),
"erin-holve": dict(
 stops=[
  ("studied", "Spark", "BA and BS, UC San Diego", "**Two degrees:** Third World studies and biology."),
  ("studied", "Fork", "MPH and MPP, UC Berkeley", "Moved from environmental science to public health."),
  ("studied", "", "PhD in public health, Johns Hopkins", ""),
  ("job", "", "Policy analyst, Kaiser Family Foundation", ""),
  ("job", "Leap", "AcademyHealth, then DC\u2019s health care agency", "Her strength: being \u201c**a good translator**.\u201d"),
  ("today", "", "Health Services Researcher", "Works on the data systems behind trustworthy health AI."),
 ],
 about="She has spent two decades in government, research and policy, using health data to improve care. She has helped create shared terms and standards for AI and data in health policy.",
 site=None),
"mayank-goel": dict(
 stops=[
  ("studied", "Spark", "BTech in computer science, GGSIP University, India", "Always about \u201c**doing more with less**.\u201d"),
  ("studied", "", "MS in computer science, Georgia Tech", ""),
  ("studied", "Fork", "PhD, University of Washington", "His advisors worked on health and on places with few resources."),
  ("today", "", "Associate Professor, Carnegie Mellon", "\u201cI talk more to **doctors** at this point than to computer scientists.\u201d"),
 ],
 about="His work has won best paper awards at CHI, UbiComp and MobiCom.",
 site=("https://www.hcii.cmu.edu/people/mayank-goel", "His Carnegie Mellon page")),
"nathan-wessler": dict(
 stops=[
  ("studied", "", "BA in political science, Swarthmore", ""),
  ("job", "Spark", "Election organizer, then ACLU organizer", ""),
  ("studied", "Fork", "JD, NYU School of Law", "\u201cOh, actually, I want to go to law school.\u201d"),
  ("job", "", "Law clerk for a federal judge", ""),
  ("job", "Turn", "ACLU fellow, then privacy lawyer", "No technical background, so he **learned on the job**."),
  ("today", "", "Deputy director, ACLU", "Won a Supreme Court case on phone privacy."),
 ],
 about="He works on free speech and privacy in the digital age. His Supreme Court win means police generally need a warrant to get your cell phone location history.",
 site=("https://www.aclu.org/bios/nathan-freed-wessler", "His ACLU page")),
"veena-dubal": dict(
 stops=[
  ("studied", "Spark", "BA, Stanford", "Wanted \u201cto have purpose in life.\u201d"),
  ("studied", "", "JD, UC Berkeley", "TA jobs and fellowships: **no law school debt**."),
  ("job", "Turn", "Public interest lawyer, Asian Law Caucus", "**Wasn’t sure** about being a professor, so she practiced law."),
  ("studied", "Leap", "PhD, UC Berkeley", "Came back, **unsure she\u2019d succeed**, and finished."),
  ("job", "", "Postdoctoral fellow, Stanford", ""),
  ("today", "", "Law professor, UC Irvine", "Studies gig workers and the apps that manage them."),
 ],
 about="Her research has been cited by courts around the world, including the California Supreme Court. She has received a Fulbright fellowship and is finishing a book on how low-income immigrant and minority workers navigate technology and changing rules.",
 site=("https://www.law.uci.edu/faculty/full-time/dubal/", "Her UC Irvine Law page"),
 try_this="Find a free labor law syllabus online. Pick one reading that looks interesting and start there."),
"maura-grossman": dict(
 stops=[
  ("studied", "Spark", "AB, Brown University", "**Hated math**, had some talent in art, and was still exploring."),
  ("studied", "", "MA and PhD in psychology, Adelphi", "Following her mom\u2019s path."),
  ("job", "", "Clinical psychologist", "**Close to a decade** treating patients."),
  ("studied", "Turn", "JD, Georgetown Law", "Went **back to school** and lived in a dorm."),
  ("job", "Leap", "Lawyer at a top New York firm", "17 years. Millions of emails led her to AI."),
  ("today", "", "Computer science professor, Waterloo", "Helps courts use AI fairly."),
 ],
 about="She serves as a special master in high-profile court cases, overseeing how technology is used to find evidence, and is an adjunct professor at Osgoode Hall Law School.",
 site=("https://cs.uwaterloo.ca/computer-science/contacts/maura-r-grossman", "Her University of Waterloo page")),
"ramesh-srinivasan": dict(
 stops=[
  ("studied", "Spark", "BS in industrial engineering, Stanford", "Also a **college radio DJ** who played in bands."),
  ("job", "Turn", "AI startup in Amsterdam", "DJed for a **pirate radio station** on the side."),
  ("moment", "Leap", "Six months on the Silk Road", "\u201cThe big thing that **changed my life**.\u201d"),
  ("studied", "", "MS, MIT Media Lab", ""),
  ("studied", "", "PhD in design, Harvard", ""),
  ("today", "", "Professor, UCLA", "Author and podcaster asking who technology really serves."),
 ],
 about="He founded UCLA\u2019s Digital Cultures Lab and has written several books. He has advised the European Union, and he hosts the Utopias podcast.",
 site=("https://seis.ucla.edu/faculty/ramesh-srinivasan/", "His UCLA page")),
"clarence-okoh": dict(
 stops=[
  ("moment", "Spark", "A big dream in 4th grade", "Supreme Court justice or **head of NASA**."),
  ("studied", "", "BA, University of Chicago", ""),
  ("job", "", "AmeriCorps member, Alabama", "Started his career in service at home."),
  ("studied", "", "JD, NYU School of Law", ""),
  ("job", "Leap", "Civil rights lawyer, NAACP Legal Defense Fund", "Challenged police surveillance."),
  ("today", "", "Civil rights lawyer, TechTonic Justice", "Fighting **harmful AI** in schools, courts and hiring."),
 ],
 about="He co-founded the NOTICE Coalition (No Tech Criminalization in Education) and was an inaugural Just Tech Fellow at the Social Science Research Council. An Alabama native, he traces his life\u2019s work to his family\u2019s experience of racial injustice in the Deep South.",
 site=None),
"jennifer-leonard": dict(
 stops=[
  ("studied", "Spark", "Liberal arts major in college", "\u201cYou could do anything with a law degree.\u201d"),
  ("studied", "", "JD, Penn Law", "Found it **very stressful**. Came back later to help students."),
  ("job", "", "Lawyer at a big law firm", "Sorted boxes of documents by hand."),
  ("job", "Turn", "City of Philadelphia Law Department", "\u201cThe emergency room for lawyers.\u201d"),
  ("job", "Leap", "Back at Penn Law", "Built a student career program, then became its **first innovation chief**."),
  ("today", "", "Founder, Creative Lawyers", "Helping the legal world adapt to AI."),
 ],
 about="She works with law firms, corporate legal departments, courts and law schools on how AI is changing legal work, from business models to what young lawyers need to learn. She co-hosts a weekly podcast on AI and the future of law.",
 site=("https://creativelawyers.net/", "Creative Lawyers")),
"syon-bhanot": dict(
 stops=[
  ("studied", "Spark", "BA, Princeton", "Interested in foreign policy and diplomacy."),
  ("job", "Turn", "A year of work in Kenya", "Including at a refugee camp. Good work, but he wanted to find what he’d be **best at**."),
  ("studied", "Fork", "MPP and PhD, Harvard Kennedy School", "\u201c**Stumbled into**\u201d the study of decision-making."),
  ("today", "", "Economics professor, Swarthmore", "Runs field experiments with governments around the world."),
 ],
 about="In Kenya, a phone program he helped test cut failed tuberculosis treatment by about two-thirds.",
 site=("https://www.swarthmore.edu/profile/syon-bhanot", "His Swarthmore page"),
 try_this="Skim the short summaries (abstracts) in a recent issue of the American Economic Review. Which ones grab you?"),
"aaron-klein": dict(
 stops=[
  ("moment", "Spark", "High school class president", "Helped **flip a vote** to rebuild his school."),
  ("studied", "Fork", "BA, Dartmouth", "An internship with Senator John Kerry."),
  ("studied", "", "MPA in economics and public finance, Princeton", ""),
  ("job", "", "Chief economist, Senate Banking Committee", "Hired just before he turned 25, then rose to chief."),
  ("job", "Leap", "U.S. Treasury", "Helped write **Dodd-Frank** after the 2008 crisis."),
  ("today", "", "Senior fellow, Brookings", "Studies how fintech and AI open or close doors to credit."),
 ],
 about="At Brookings, he focuses on financial technology, regulation and the future of payments.",
 site=("https://www.brookings.edu/people/aaron-klein/", "His Brookings page")),
"alex-rosenblat": dict(
 stops=[
  ("studied", "", "BA in history, McGill", "A **history major** who now studies tech."),
  ("studied", "", "MA in sociology, Queen\u2019s University", ""),
  ("job", "Spark", "Researcher, Data & Society", ""),
  ("job", "Fork", "Author of Uberland", "Rode **5,000+ miles** with drivers."),
  ("job", "Turn", "Head of marketplace policy, Uber", "**Three years** on the inside."),
  ("studied", "", "PhD in sociology, Portsmouth, 2026", ""),
  ("today", "", "Research director, The Markup", "Investigating AI and patient privacy."),
 ],
 about="Her PhD thesis at the University of Portsmouth is called The Algorithmic Manager. Her work and commentary have been featured in The New York Times and The Wall Street Journal.",
 site=("https://alexrosenblat.com/", "Her website")),
"jathan-sadowski": dict(
 stops=[
  ("studied", "Spark", "Polymer chemistry major, RIT", "Worked in a lab as a lab assistant."),
  ("studied", "Fork", "Philosophy degree, RIT", "**One elective** changed his major."),
  ("studied", "Leap", "PhD, Arizona State", "Science and technology studies. Researched smart cities."),
  ("today", "", "Associate professor, Monash University", "Teaches **computer science students** to question the tech they build."),
 ],
 about="He wrote Too Smart and The Mechanic and the Luddite, and co-hosts the weekly podcast This Machine Kills.",
 site=("https://www.jathansadowski.com/", "His website")),
"kentaro-toyama": dict(
 stops=[
  ("studied", "Spark", "AB in physics, Harvard", "Always wanted to be a research scientist."),
  ("studied", "", "PhD in computer science, Yale", ""),
  ("job", "", "Computer vision researcher, Microsoft", ""),
  ("job", "", "Math teacher in Ghana", ""),
  ("job", "Turn", "Co-founder, Microsoft Research India", "Tools that worked in tests **hit problems** in real life. He asked why."),
  ("today", "", "Professor, University of Michigan", "Studies how technology affects marginalized communities."),
 ],
 about="In 2025 he was inducted into the ACM SIGCHI Academy and won a SIGCHI Societal Impact Award. He is also a fellow of the Dalai Lama Center for Ethics and Transformative Values at MIT.",
 site=("https://www.si.umich.edu/people/kentaro-toyama", "His University of Michigan page")),
"berkeley-dietvorst": dict(
 stops=[
  ("studied", "Spark", "Finance major, Wharton", "Investing is about prediction."),
  ("studied", "Fork", "BS in economics, Wharton", "\u201c**Just by chance**,\u201d took classes on how people decide."),
  ("studied", "", "PhD in decision processes, Wharton", ""),
  ("today", "", "Professor of marketing, Chicago Booth", "Coined the term **\u201calgorithm aversion.\u201d**"),
 ],
 about="His follow-up research found that giving people even a tiny amount of control over an algorithm\u2019s output is often enough to get them to use it.",
 site=("https://www.chicagobooth.edu/faculty/directory/d/berkeley-j-dietvorst", "His Chicago Booth page")),
"daniel-whiteson": dict(
 stops=[
  ("moment", "Spark", "Grew up in Los Alamos", "His physics teacher was also a working physicist."),
  ("studied", "", "BA in physics and computer science, Rice", "A **double major**."),
  ("job", "Turn", "Summer lab jobs", "Plasma physics, then lasers. **Neither was fun**, so he kept looking."),
  ("studied", "", "Fulbright fellow, Copenhagen", ""),
  ("studied", "Fork", "PhD in physics, UC Berkeley", "Chose it over computer science."),
  ("today", "", "Professor, UC Irvine", "Uses machine learning to hunt for new particles at CERN."),
 ],
 about="He is a fellow of the American Physical Society. He writes popular physics books with cartoonists and co-hosts the podcast Daniel and Kelly\u2019s Extraordinary Universe.",
 site=("https://sites.uci.edu/daniel/", "His UC Irvine website")),
"artemis-spyrou": dict(
 stops=[
  ("moment", "Spark", "Planned to teach high school", "She **didn\u2019t know her job existed**."),
  ("studied", "Fork", "Physics, Aristotle University of Thessaloniki", "Found nuclear astrophysics near the end."),
  ("moment", "Turn", "A hospital field trip", "Curious about nuclear medicine, but \u201c**I almost passed out**.\u201d"),
  ("studied", "", "PhD in physics, National Technical University of Athens", ""),
  ("today", "", "Professor, Michigan State and FRIB", "Recreates the nuclear reactions inside stars."),
 ],
 about="She has led education and outreach for the lab, and in 2021 she was elected a fellow of the American Physical Society.",
 site=("https://www.artemisspyrou.com/", "Her website")),
"michael-zevin": dict(
 stops=[
  ("moment", "Spark", "Loved dinosaurs as a kid", ""),
  ("studied", "", "BS in astronomy and physics, Illinois", "Plus a **minor in music performance**."),
  ("job", "Turn", "Musician and planetarium educator", "**Played music** and taught science."),
  ("studied", "Leap", "PhD, Northwestern", "LIGO\u2019s first discovery came in his first year."),
  ("job", "", "NASA Hubble Fellow, University of Chicago", ""),
  ("today", "", "Astronomer, Adler Planetarium", "**Back at the planetarium** where he once taught."),
 ],
 about="He is one of the lead researchers of Gravity Spy, which sorts real signals from noise in data from the LIGO detectors.",
 site=("https://michaelzevin.com/", "His website")),
"brian-oshea": dict(
 stops=[
  ("studied", "Spark", "Electrical engineering major, Illinois", "His first major, and he liked it."),
  ("studied", "Fork", "Engineering physics degree, Illinois", "One inspiring physics class **changed his major**."),
  ("job", "Leap", "Undergrad researcher, supercomputing center", "Offered to work **for free**. Simulated galaxies."),
  ("studied", "", "PhD in physics, Illinois", ""),
  ("job", "", "Postdoc, Los Alamos National Laboratory", ""),
  ("today", "", "Professor, Michigan State", "Runs virtual universes."),
 ],
 about="He co-wrote several open-source tools, including the Enzo simulation code used by astrophysicists around the world, and was elected a fellow of the American Physical Society in 2016.",
 site=("https://web.pa.msu.edu/people/osheabr/", "His Michigan State website")),
"noah-kurinsky": dict(
 stops=[
  ("moment", "Spark", "A high school research project", "He **didn’t finish it**, but found he loved research."),
  ("studied", "Fork", "Engineering physics and astrophysics, Tufts", "Learned C++ \u201cinstead of taking more French.\u201d"),
  ("studied", "Leap", "PhD, Stanford", "Got **obsessed with dark matter**."),
  ("job", "", "Lederman Fellow, Fermilab", "Saw qubits were like his detectors."),
  ("today", "", "Senior scientist, SLAC", "Builds quantum sensors to search for dark matter."),
 ],
 about="In 2022 he received a Department of Energy Early Career Award to develop dark matter detectors built from qubits.",
 site=("https://dmqis.stanford.edu/people/noah-kurinsky", "His lab, DMQIS")),
"shohini-ghose": dict(
 stops=[
  ("moment", "Spark", "A curious kid in India", "Loved mysteries, puzzles and the unknown."),
  ("studied", "Fork", "Physics and math, Miami University (Ohio)", "A **double major**. First quantum research one summer."),
  ("studied", "Leap", "PhD in physics, University of New Mexico", "Finished **just as quantum computing took off**."),
  ("today", "", "Professor, Wilfrid Laurier University", "Founded its Centre for Women in Science."),
 ],
 about="She and her colleagues were the first to observe a link between chaos and quantum entanglement. She holds one of Canada’s five regional NSERC Chairs for Women in Science and Engineering.",
 site=("https://www.wlu.ca/academics/faculties/faculty-of-science/faculty-profiles/shohini-ghose/index.html", "Her Laurier page")),
}

P["maxwell-libbrecht"] = dict(
 stops=[
  ("moment", "Spark", "Articles he read online", "In high school, they convinced him computer science was \u201c**an exciting place to be**.\u201d"),
  ("studied", "Fork", "BS in computer science, Stanford", "Joined a **biology** research group."),
  ("job", "", "Software engineer, DNAnexus", ""),
  ("studied", "", "PhD, University of Washington", "His first talks were \u201cquite terrible,\u201d but speaking well \u201c**just comes with practice**.\u201d"),
  ("today", "", "Associate professor, SFU", "Uses machine learning to map the human genome."),
 ],
 about="He is one of the data analysts in ENCODE, a large group of researchers working out what each part of the human genome does. His group also studies how the bacteria that cause tuberculosis become resistant to antibiotics.",
 site=("https://www.sfu.ca/fas/computing/people/faculty/faculty-members/maxwl.html", "His Simon Fraser University page"))

# Fuller lines for the guest pages (the guessing game keeps the short ones, so nothing gives the answer away). The printed card has less room,
# so it keeps the short line above. (guest, headline exactly as above): line
WEB = {
 ("alex-rosenblat", "Researcher, Data & Society"): "When it had a couple of employees.",
 ("alex-rosenblat", "Author of Uberland"): "Rode 5,000+ miles with drivers in 25 cities.",
 ("alex-rosenblat", "Head of marketplace policy, Uber"): "**Three years inside** the company she had studied.",
 ("alex-rosenblat", "PhD in sociology, Portsmouth, 2026"): "Her thesis draws on her fieldwork with drivers. By then she was already writing for The Markup.",
 ("julia-adler-milstein", "AB in human biology, Stanford"): "She always knew she was interested in health care.",
 ("julia-adler-milstein", "Health care consultant, Accenture"): "She learned how health care works, and that consulting wasn\u2019t her career.",
 ("gabriel-wardi", "Emergency room volunteer, Atlanta"): "He handed out blankets and answered questions. It **shaped his idea of medicine**.",
 ("natalie-pageler", "Informatics leader, Stanford"): "She led in a field that **didn\u2019t exist** when she was in college.",
 ("nathan-wessler", "Election organizer, then ACLU organizer"): "He started with a job in an election year, right after college.",
 ("ramesh-srinivasan", "Six months on the Silk Road"): "He backpacked from Amsterdam to western China. \u201cThe big thing that **changed my life**.\u201d",
 ("daniel-whiteson", "Summer lab jobs"): "Plasma physics, then lasers. **Neither was fun**, so he kept looking until particle physics: \u201cthis was my thing.\u201d",
 ("daniel-whiteson", "PhD in physics, UC Berkeley"): "He chose physics over computer science, to answer questions about the universe.",
 ("michael-zevin", "Loved dinosaurs as a kid"): "Now he calls himself a \u201c**stellar paleontologist**\u201d because he studies what stars leave behind.",
 ("brian-oshea", "Professor, Michigan State"): "Simulates galaxies and runs the university\u2019s supercomputing center.",
 ("noah-kurinsky", "Lederman Fellow, Fermilab"): "He noticed that quantum chips had a lot in common with his detectors.",
}
# Where in the interview the guest talks about a stop: (guest, headline exactly as above): their words, word for word.
# The guest page links the stop to that second of the video (quote_times.py). Leave a stop out if they don't talk about it.
MOMENTS = {
 ("christopher-longhurst", "MD, UC Davis"): "It was something I found during medical school, when I was looking for a way to marry",
 ("christopher-longhurst", "MS in medical informatics, UC Davis"): "I was able to take time off between my third and fourth years of medical school",
 ("christopher-longhurst", "Pediatrician and tech leader, Stanford"): "my career started way back in 2003 and 2004",
 ("julia-adler-milstein", "Health care consultant, Accenture"): "My career started in management consulting",
 ("julia-adler-milstein", "Research job at a big health system"): "I was a research assistant, just an entry-level position",
 ("julia-adler-milstein", "PhD in health policy, Harvard"): "But I did have to forge my own way",
 ("gabriel-wardi", "BS in biomedical engineering, Georgia Tech"): "I was at Georgia Tech, a great undergraduate school",
 ("gabriel-wardi", "Emergency room volunteer, Atlanta"): "The reason I got into emergency medicine is that it was the first place I volunteered",
 ("natalie-pageler", "BS in engineering physics, University of Arizona"): "I had an engineering background in undergrad",
 ("natalie-pageler", "MD, Stanford"): "I had a background in engineering and went to medical school.",
 ("natalie-pageler", "Children’s ICU doctor in training"): "When I was going through my training, my residency and my fellowship",
 ("erin-holve", "MPH and MPP, UC Berkeley"): "I started in high school thinking more about environmental science",
 ("erin-holve", "AcademyHealth, then DC’s health care agency"): "what I realized early on was that I was a good translator",
 ("mayank-goel", "BTech in computer science, GGSIP University, India"): "even in middle school, the projects I used to do were always about doing more with less",
 ("mayank-goel", "PhD, University of Washington"): "My advisors there at the University of Washington",
 ("mayank-goel", "Associate Professor, Carnegie Mellon"): "I talk more to doctors at this point than to computer",
 ("nathan-wessler", "BA in political science, Swarthmore"): "I was a political science major in college",
 ("nathan-wessler", "Election organizer, then ACLU organizer"): "I graduated from college in a presidential election year",
 ("nathan-wessler", "JD, NYU School of Law"): "It was really through my couple of years at the ACLU as a field organizer",
 ("nathan-wessler", "Law clerk for a federal judge"): "After I graduated from law school, I clerked for a judge for a year",
 ("nathan-wessler", "ACLU fellow, then privacy lawyer"): "I don’t have a technical background at all",
 ("nathan-wessler", "Deputy director, ACLU"): "which I argued in 2017, the Supreme Court held",
 ("veena-dubal", "BA, Stanford"): "I remember thinking, even in college",
 ("veena-dubal", "JD, UC Berkeley"): "TA’d my way through a lot of law school",
 ("veena-dubal", "Public interest lawyer, Asian Law Caucus"): "I actually stopped out of graduate school and practiced public interest law",
 ("veena-dubal", "PhD, UC Berkeley"): "When I went back to the academy, I really wasn’t sure if I would succeed",
 ("maura-grossman", "AB, Brown University"): "When I was at Brown University, I had no idea",
 ("maura-grossman", "MA and PhD in psychology, Adelphi"): "My mother was a clinical psychologist",
 ("maura-grossman", "Clinical psychologist"): "So I became a clinical psychologist",
 ("maura-grossman", "JD, Georgetown Law"): "So in my 30s, I went back to law school full-time",
 ("maura-grossman", "Lawyer at a top New York firm"): "Then I started doing some research, because we had a problem at the firm",
 ("maura-grossman", "Computer science professor, Waterloo"): "So I came up to the University of Waterloo",
 ("ramesh-srinivasan", "BS in industrial engineering, Stanford"): "a huge influence on me was being a college radio DJ",
 ("ramesh-srinivasan", "AI startup in Amsterdam"): "When I finished college, I worked at a startup out of the University of Amsterdam",
 ("ramesh-srinivasan", "Six months on the Silk Road"): "And then the big thing that changed my life",
 ("clarence-okoh", "A big dream in 4th grade"): "When I was a kid in the fourth grade",
 ("jennifer-leonard", "Liberal arts major in college"): "At that time, a lot of people were going to law school",
 ("jennifer-leonard", "JD, Penn Law"): "I found the learning conditions very stressful.",
 ("jennifer-leonard", "Lawyer at a big law firm"): "sitting in a conference room with potentially hundreds of bankers’ boxes",
 ("jennifer-leonard", "City of Philadelphia Law Department"): "So I left the law firm pretty quickly",
 ("jennifer-leonard", "Back at Penn Law"): "Eventually I became the chief innovation officer at Penn",
 ("jennifer-leonard", "Founder, Creative Lawyers"): "I own a company called Creative Lawyers.",
 ("syon-bhanot", "BA, Princeton"): "in college I was more interested in foreign policy and diplomacy.",
 ("syon-bhanot", "A year of work in Kenya"): "One moment was after college, when I worked for a year in Kenya",
 ("syon-bhanot", "MPP and PhD, Harvard Kennedy School"): "So I took some other classes and sort of stumbled into",
 ("aaron-klein", "High school class president"): "I became high school class president",
 ("aaron-klein", "BA, Dartmouth"): "So I went off to Dartmouth College with a desire for public service",
 ("aaron-klein", "MPA in economics and public finance, Princeton"): "So I was very fortunate to go straight through and get accepted to Princeton",
 ("aaron-klein", "Chief economist, Senate Banking Committee"): "slightly before my 25th birthday, I was hired",
 ("alex-rosenblat", "Researcher, Data & Society"): "I joined the Data & Society Research Institute back when it had only a couple of employees.",
 ("alex-rosenblat", "Head of marketplace policy, Uber"): "I joined Uber a couple of years after I’d finished seven years of fieldwork",
 ("alex-rosenblat", "Research director, The Markup"): "What I’ve been doing in my current role",
 ("jathan-sadowski", "Polymer chemistry major, RIT"): "I started my undergrad career as a polymer chemistry major",
 ("jathan-sadowski", "Philosophy degree, RIT"): "I took an elective on critical thinking",
 ("jathan-sadowski", "PhD, Arizona State"): "I did my PhD research on smart cities",
 ("kentaro-toyama", "AB in physics, Harvard"): "For as long as I’ve been conscious, I’ve wanted to be a research scientist",
 ("kentaro-toyama", "Co-founder, Microsoft Research India"): "there was certainly a period of my life, at the research lab I helped found",
 ("berkeley-dietvorst", "Finance major, Wharton"): "When I was an undergrad, I was actually a finance major first.",
 ("berkeley-dietvorst", "BS in economics, Wharton"): "by chance",
 ("berkeley-dietvorst", "PhD in decision processes, Wharton"): "One of the coolest problems I ran into early in my PhD program",
 ("berkeley-dietvorst", "Professor of marketing, Chicago Booth"): "Algorithm aversion is a tendency people sometimes have",
 ("daniel-whiteson", "Grew up in Los Alamos"): "I grew up in Los Alamos",
 ("daniel-whiteson", "Summer lab jobs"): "I spent two summers working in plasma physics labs",
 ("daniel-whiteson", "PhD in physics, UC Berkeley"): "When I graduated, I thought about going to grad school in computer science or physics",
 ("daniel-whiteson", "Professor, UC Irvine"): "That’s exactly my research: using machine learning to find patterns",
 ("artemis-spyrou", "Planned to teach high school"): "when I was in high school, I didn’t even know this field existed.",
 ("artemis-spyrou", "Physics, Aristotle University of Thessaloniki"): "I went to the University of Thessaloniki in Greece for my undergrad.",
 ("artemis-spyrou", "A hospital field trip"): "I was also interested in nuclear medicine",
 ("michael-zevin", "Loved dinosaurs as a kid"): "I guess I would say that I’m a stellar paleontologist.",
 ("michael-zevin", "BS in astronomy and physics, Illinois"): "I did my undergraduate studies in physics and astronomy",
 ("michael-zevin", "PhD, Northwestern"): "As a beginning graduate student",
 ("michael-zevin", "Astronomer, Adler Planetarium"): "Being an astronomer at a planetarium",
 ("brian-oshea", "Electrical engineering major, Illinois"): "I actually started college as an electrical engineer",
 ("brian-oshea", "Engineering physics degree, Illinois"): "But I happened to take a physics class",
 ("brian-oshea", "Undergrad researcher, supercomputing center"): "While I was an undergraduate, I got involved in a research experience",
 ("noah-kurinsky", "A high school research project"): "I had a quarter where I was able to do an independent research study",
 ("noah-kurinsky", "Engineering physics and astrophysics, Tufts"): "I chose a school that had an engineering physics curriculum",
 ("noah-kurinsky", "PhD, Stanford"): "I just got very obsessed with the question of what dark matter is",
 ("noah-kurinsky", "Lederman Fellow, Fermilab"): "I was doing some dark matter work in a shallow mine at Fermilab",
 ("shohini-ghose", "A curious kid in India"): "I was born and raised in India",
 ("shohini-ghose", "Physics and math, Miami University (Ohio)"): "I did a double major in physics and mathematics",
 ("shohini-ghose", "PhD in physics, University of New Mexico"): "I got my PhD just at the time when the whole area of connecting quantum to computing was happening.",
}
_bad = [k for k in {**WEB, **MOMENTS} if k[1] not in [s[2] for s in P[k[0]]["stops"]]]
if _bad: raise SystemExit(f"paths.py: no such stop for a WEB or MOMENTS line: {_bad}")
def web(slug):
    """A guest's stops with the fuller lines, for the guest page."""
    return [(k, tag, h, WEB.get((slug, h), line)) for k, tag, h, line in P[slug]["stops"]]

TRY = {
 "mayank-goel": "Each week, pick one new tech tool and look up what people are building with it.",
 "brian-oshea": "Take as much math as you can, aiming for calculus, and try one programming class.",
}
