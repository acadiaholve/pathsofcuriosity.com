# Path Finder "From college to today" trail for every guest (Acadia, Dec 22, 2026).
# Each stop: (kind, tag, headline, line)
#   kind: "studied" (cap icon), "job" (briefcase), "moment" (spark), "today" (flag, last stop)
#   tag: small label on the right (Spark, Fork, Detour, Leap) or ""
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
  ("studied", "Detour", "MS in medical informatics, UC Davis", "**Paused medical school** to earn it."),
  ("job", "", "Pediatrician and tech leader, Stanford", ""),
  ("job", "Leap", "UC San Diego Health", "Built a **mission control center**."),
  ("today", "", "CEO, Seattle Children\u2019s Hospital", "Using data and AI to make care better for kids."),
 ],
 about="He is an elected fellow of the American College of Medical Informatics. His master\u2019s thesis used AI to help diagnose heart murmurs in children.",
 site=("https://www.seattlechildrens.org/directory/christopher-longhurst/", "His Seattle Children\u2019s page")),
"julia-adler-milstein": dict(
 stops=[
  ("studied", "Spark", "AB in human biology, Stanford", ""),
  ("job", "Fork", "Health care consultant, Accenture", ""),
  ("job", "Detour", "Research job at a big health system", "\u201cOh, I **really love research**.\u201d"),
  ("studied", "", "PhD in health policy, Harvard", "No program fit, so she **forged her own path**."),
  ("job", "", "Professor, University of Michigan", ""),
  ("today", "", "Chief of clinical informatics, UCSF", "Studies how AI changes doctors\u2019 work."),
 ],
 about="She has more than 250 peer-reviewed publications that have shaped federal and state health policy, especially around AI. She was elected to the National Academy of Medicine in 2019, one of its youngest members.",
 site=("https://profiles.ucsf.edu/julia.adler-milstein", "Her UCSF profile")),
"gabriel-wardi": dict(
 stops=[
  ("studied", "Spark", "BS in biomedical engineering, Georgia Tech", "Felt **engineering wasn\u2019t his calling**."),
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
  ("job", "Detour", "Children\u2019s ICU doctor in training", "A new records system **got her hooked**."),
  ("studied", "", "MEd in medical education, University of Cincinnati", ""),
  ("job", "Leap", "Informatics leader, Stanford", ""),
  ("today", "", "Chief information officer, Seattle Children\u2019s", "Shaping safe AI for kids."),
 ],
 about="She is board certified in pediatrics, pediatric critical care and clinical informatics. Her work focuses on safe, ethical and meaningful uses of AI for children and families.",
 site=("https://www.seattlechildrens.org/media/press-releases/new-chief-information-officer/", "Seattle Children\u2019s news release")),
"erin-holve": dict(
 stops=[
  ("studied", "Spark", "BA and BS, UC San Diego", "**Two degrees:** Third World studies and biology."),
  ("studied", "Fork", "MPH and MPP, UC Berkeley", ""),
  ("studied", "", "PhD in public health, Johns Hopkins", ""),
  ("job", "", "Policy analyst, Kaiser Family Foundation", ""),
  ("job", "Leap", "AcademyHealth, then DC\u2019s health care agency", "Found she was \u201c**a good translator**.\u201d"),
  ("today", "", "Health Services Researcher", "Works on the data systems behind trustworthy health AI."),
 ],
 about="Over two decades she has worked across government, research and policy to turn health data into evidence that improves care. She has helped create shared language and standards for AI and data in health policy, so patients, clinicians and technologists can understand one another.",
 site=None),
"mayank-goel": dict(
 stops=[
  ("studied", "Spark", "BTech in computer science, GGSIP University, India", "Always about \u201c**doing more with less**.\u201d"),
  ("studied", "", "MS in computer science, Georgia Tech", ""),
  ("studied", "Fork", "PhD, University of Washington", "His advisors worked on health and on places with few resources."),
  ("today", "", "Professor, Carnegie Mellon", "\u201cI talk more to **doctors** at this point than to computer scientists.\u201d"),
 ],
 about="His lab has built earbuds that measure blood pressure, smartwatches that detect medication levels through the skin, and sensors that catch early signs of illness. His work has won best paper awards at CHI, UbiComp and MobiCom.",
 site=("https://www.hcii.cmu.edu/people/mayank-goel", "His Carnegie Mellon page")),
"nathan-wessler": dict(
 stops=[
  ("studied", "", "BA in political science, Swarthmore", "**No tech background** yet."),
  ("job", "Spark", "Election organizer, then ACLU organizer", ""),
  ("studied", "Fork", "JD, NYU School of Law", "\u201cOh, actually, I want to go to law school.\u201d"),
  ("job", "", "Law clerk for a federal judge", ""),
  ("job", "Detour", "ACLU fellow, then privacy lawyer", "A tech job **he had no experience in**."),
  ("today", "", "Deputy director, ACLU", "Won a Supreme Court case on phone privacy."),
 ],
 about="He works on free speech and privacy in the digital age. His Supreme Court win means police generally need a warrant to get your cell phone location history.",
 site=("https://www.aclu.org/bios/nathan-freed-wessler", "His ACLU page")),
"veena-dubal": dict(
 stops=[
  ("studied", "Spark", "BA, Stanford", "Wanted \u201cto have purpose in life.\u201d"),
  ("studied", "", "JD, UC Berkeley", "TA jobs and fellowships: **no law school debt**."),
  ("job", "Detour", "Public interest lawyer, Asian Law Caucus", "**Took a break from her PhD** to practice law."),
  ("studied", "Leap", "PhD, UC Berkeley", "Came back and studied San Francisco\u2019s taxi drivers."),
  ("job", "", "Postdoctoral fellow, Stanford", ""),
  ("today", "", "Law professor, UC Irvine", "Studies gig workers and the apps that manage them."),
 ],
 about="Her research has been cited by courts around the world, including the California Supreme Court. She has received a Fulbright fellowship and is finishing a book on how low-income immigrant and minority workers navigate technology and changing rules.",
 site=("https://www.law.uci.edu/faculty/full-time/dubal/", "Her UC Irvine Law page"),
 try_this="Find a free labor law syllabus online. Pick one reading that looks interesting and start there."),
"maura-grossman": dict(
 stops=[
  ("studied", "Spark", "AB, Brown University", "Loved art, hated math, and had no plan yet."),
  ("studied", "", "MA and PhD in psychology, Adelphi", "Following her mom\u2019s path."),
  ("job", "", "Clinical psychologist", "**Close to a decade** treating patients."),
  ("studied", "Detour", "JD, Georgetown Law", "Back to school **in her 30s**, living in a dorm."),
  ("job", "Leap", "Lawyer at a top New York firm", "17 years. Millions of emails led her to AI."),
  ("today", "", "Computer science professor, Waterloo", "Helps courts use AI fairly."),
 ],
 about="She serves as a special master in high-profile court cases, overseeing how technology is used to find evidence, and is an adjunct professor at Osgoode Hall Law School.",
 site=("https://cs.uwaterloo.ca/computer-science/contacts/maura-r-grossman", "Her University of Waterloo page")),
"ramesh-srinivasan": dict(
 stops=[
  ("studied", "Spark", "BS in industrial engineering, Stanford", "Also a **college radio DJ** who played in bands."),
  ("job", "Detour", "AI startup in Amsterdam", "DJed for a **pirate radio station** on the side."),
  ("studied", "", "MS, MIT Media Lab", ""),
  ("studied", "", "PhD in design, Harvard", ""),
  ("today", "", "Professor, UCLA", "Author and podcaster asking who technology really serves."),
 ],
 about="He founded UCLA\u2019s Digital Cultures Lab and has written several books. He has advised the White House and the European Union, and he hosts the Utopias podcast.",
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
 about="He co-founded the NOTICE Coalition (No Tech Criminalization in Education) and was an inaugural Just Tech Fellow at the Social Science Research Council. An Alabama native, he traces his life\u2019s work to his family\u2019s history of racial injustice in the Deep South.",
 site=None),
"jennifer-leonard": dict(
 stops=[
  ("studied", "Spark", "Liberal arts major in college", "\u201cYou could do anything with a law degree.\u201d"),
  ("studied", "", "JD, Penn Law", "She **didn\u2019t thrive** in law school."),
  ("job", "", "Lawyer at a big law firm", "Left pretty quickly."),
  ("job", "Detour", "City of Philadelphia Law Department", "\u201cThe emergency room for lawyers.\u201d"),
  ("job", "Leap", "Back at Penn Law", "Built a student career program, then became its **first innovation chief**."),
  ("today", "", "Founder, Creative Lawyers", "Helping the legal world adapt to AI."),
 ],
 about="She works with law firms, corporate legal departments, courts and law schools on how AI is changing legal work, from business models to what young lawyers need to learn. She co-hosts a weekly podcast on AI and the future of law.",
 site=("https://creativelawyers.net/", "Creative Lawyers")),
"syon-bhanot": dict(
 stops=[
  ("studied", "Spark", "BA, Princeton", "Interested in foreign policy and diplomacy."),
  ("job", "Detour", "A year of work in Kenya", "Including at a refugee camp. Good work, but **not his best fit**."),
  ("studied", "Fork", "MPP and PhD, Harvard Kennedy School", "\u201c**Stumbled into**\u201d the study of decision-making."),
  ("today", "", "Economics professor, Swarthmore", "Runs field experiments with governments around the world."),
 ],
 about="His experiments range from water conservation in California to health programs in Kenya, where a phone program he helped test cut failed tuberculosis treatment by about two-thirds.",
 site=("https://www.swarthmore.edu/profile/syon-bhanot", "His Swarthmore page"),
 try_this="Skim the short summaries (abstracts) in a recent issue of the American Economic Review. Which ones grab you?"),
"aaron-klein": dict(
 stops=[
  ("moment", "Spark", "High school class president", "His rally **flipped a vote** to rebuild his school."),
  ("studied", "Fork", "BA, Dartmouth", "An internship with Senator John Kerry."),
  ("studied", "", "MPA in economics and public finance, Princeton", ""),
  ("job", "", "Chief economist, Senate Banking Committee", ""),
  ("job", "Leap", "U.S. Treasury", "Helped write **Dodd-Frank** after the 2008 crisis."),
  ("today", "", "Senior fellow, Brookings", "Studies how fintech and AI open or close doors to credit."),
 ],
 about="He holds the Miriam K. Carliner Chair at Brookings, where he focuses on financial technology, regulation and the future of payments.",
 site=("https://www.brookings.edu/people/aaron-klein/", "His Brookings page")),
"alex-rosenblat": dict(
 stops=[
  ("studied", "", "BA in history, McGill", "A **history major**, not an engineer."),
  ("studied", "", "MA in sociology, Queen\u2019s University", ""),
  ("job", "Spark", "Researcher, Data & Society", "When it had a couple of employees."),
  ("job", "Fork", "Author of Uberland", "Rode 5,000+ miles with drivers in 25 cities."),
  ("job", "Detour", "Head of marketplace policy, Uber", "**Three years inside** the company she had studied."),
  ("today", "", "Research director, The Markup", "Investigating AI and patient privacy."),
 ],
 about="She holds a PhD in sociology from the University of Portsmouth. Her work and commentary have been featured in The New York Times and The Wall Street Journal.",
 site=("https://alexrosenblat.com/", "Her website")),
"jathan-sadowski": dict(
 stops=[
  ("studied", "Spark", "Polymer chemistry major, RIT", "Worked in a lab as a lab assistant."),
  ("studied", "Fork", "Philosophy degree, RIT", "**One elective** changed his major."),
  ("studied", "Leap", "PhD, Arizona State", "Science and technology studies. Researched smart cities."),
  ("today", "", "Associate professor, Monash University", "Teaches **computer science students** to question the tech they build."),
 ],
 about="He wrote Too Smart and The Mechanic and the Luddite, and co-hosts This Machine Kills, a weekly podcast about the political economy of technology.",
 site=("https://www.jathansadowski.com/", "His website")),
"kentaro-toyama": dict(
 stops=[
  ("studied", "Spark", "AB in physics, Harvard", "Always wanted to be a research scientist."),
  ("studied", "", "PhD in computer science, Yale", ""),
  ("job", "", "Computer vision researcher, Microsoft", ""),
  ("job", "", "Math teacher in Ghana", ""),
  ("job", "Detour", "Co-founder, Microsoft Research India", "Lab ideas failed in real life, so he **turned to people**."),
  ("today", "", "Professor, University of Michigan", "Studies how technology affects marginalized communities."),
 ],
 about="In 2025 he was inducted into the ACM SIGCHI Academy and won a SIGCHI Societal Impact Award. He is also a fellow of the Dalai Lama Center for Ethics and Transformative Values at MIT.",
 site=("https://www.si.umich.edu/people/kentaro-toyama", "His University of Michigan page")),
"berkeley-dietvorst": dict(
 stops=[
  ("studied", "Spark", "Finance major, Wharton", "Investing is about prediction."),
  ("studied", "Fork", "BS in economics, Wharton", "\u201c**Just by chance**,\u201d a class on how people decide."),
  ("studied", "", "PhD in decision processes, Wharton", ""),
  ("today", "", "Professor of marketing, Chicago Booth", "Coined the term **\u201calgorithm aversion.\u201d**"),
 ],
 about="His follow-up research found that giving people even a tiny amount of control over an algorithm\u2019s output is often enough to get them to use it.",
 site=("https://www.chicagobooth.edu/faculty/directory/d/berkeley-j-dietvorst", "His Chicago Booth page")),
"daniel-whiteson": dict(
 stops=[
  ("moment", "Spark", "Grew up in Los Alamos", "His physics teacher was also a working physicist."),
  ("studied", "", "BA in physics and computer science, Rice", "A **double major**."),
  ("job", "Detour", "Summer lab jobs", "Plasma physics, then fixing a laser. **Didn\u2019t enjoy either.**"),
  ("studied", "", "Fulbright fellow, Copenhagen", ""),
  ("studied", "Fork", "PhD in physics, UC Berkeley", "Particle physics: \u201cthis was my thing.\u201d"),
  ("today", "", "Professor, UC Irvine", "Uses machine learning to hunt for new particles at CERN."),
 ],
 about="He is a fellow of the American Physical Society. He writes popular physics books with cartoonists and co-hosts the podcast Daniel and Kelly\u2019s Extraordinary Universe.",
 site=("https://sites.uci.edu/daniel/", "His UC Irvine website")),
"artemis-spyrou": dict(
 stops=[
  ("moment", "Spark", "Planned to teach high school", "She **didn\u2019t know her job existed**."),
  ("studied", "Fork", "Physics, Aristotle University of Thessaloniki", "Found nuclear astrophysics near the end."),
  ("moment", "Detour", "A hospital field trip", "Curious about nuclear medicine, but \u201c**I almost passed out**.\u201d"),
  ("studied", "", "PhD in physics, National Technical University of Athens", ""),
  ("today", "", "Professor, Michigan State and FRIB", "Recreates the nuclear reactions inside stars."),
 ],
 about="She has led education and outreach for the lab, and in 2021 she was elected a fellow of the American Physical Society.",
 site=("https://www.artemisspyrou.com/", "Her website")),
"michael-zevin": dict(
 stops=[
  ("moment", "Spark", "Loved dinosaurs as a kid", ""),
  ("studied", "", "BS in astronomy and physics, Illinois", "Plus a **minor in music performance**."),
  ("job", "Detour", "Musician and planetarium educator", "Took a couple of years off school."),
  ("studied", "Leap", "PhD, Northwestern", "LIGO\u2019s first discovery came in his first year."),
  ("job", "", "NASA Hubble Fellow, University of Chicago", ""),
  ("today", "", "Astronomer, Adler Planetarium", "**Back at the planetarium** where he once taught."),
 ],
 about="He is one of the lead researchers of Gravity Spy, where volunteers and machine learning work together to sort real signals from noise in LIGO\u2019s data.",
 site=("https://michaelzevin.com/", "His website")),
"brian-oshea": dict(
 stops=[
  ("studied", "Spark", "Electrical engineering major, Illinois", "He enjoyed it."),
  ("studied", "Fork", "Engineering physics degree, Illinois", "One inspiring physics class **changed his major**."),
  ("job", "Leap", "Undergrad researcher, supercomputing center", "Offered to work **for free**. Simulated galaxies."),
  ("studied", "", "PhD in physics, Illinois", ""),
  ("job", "", "Postdoc, Los Alamos National Laboratory", ""),
  ("today", "", "Professor, Michigan State", "Simulates galaxies and leads ICER."),
 ],
 about="He co-wrote several open-source tools, including the Enzo simulation code used by astrophysicists around the world, and was elected a fellow of the American Physical Society in 2016.",
 site=("https://web.pa.msu.edu/people/osheabr/", "His Michigan State website")),
"noah-kurinsky": dict(
 stops=[
  ("moment", "Spark", "A high school research project", "He didn\u2019t finish it, but **loved researching**."),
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
  ("studied", "Fork", "Physics and math, Miami University", "A **double major**. First quantum research one summer."),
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
  ("studied", "", "PhD, University of Washington", "Of his first talks: \u201c**quite terrible**.\u201d"),
  ("today", "", "Associate professor, SFU", "Uses machine learning to map the human genome."),
 ],
 about="He is one of the data analysts in ENCODE, a large group of researchers working out what each part of the human genome does. His group also studies how the bacteria that cause tuberculosis become resistant to antibiotics.",
 site=("https://www.sfu.ca/fas/computing/people/faculty/faculty-members/maxwl.html", "His Simon Fraser University page"))

TRY = {
 "mayank-goel": "Each week, pick one new tech tool and look up what people are building with it.",
 "brian-oshea": "Take as much math as you can, aiming for calculus, and try one programming class.",
}
