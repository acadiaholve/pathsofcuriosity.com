"""Words for Career Day in a Box. build.py turns them into the files in teach/career-day/.
Clip times are seconds of the YouTube video, cut shorter than the clip guide's so three tables fit in one class period.
Each clip starts at a question from Acadia and stops just before the next one (times from the transcripts)."""

# The clip everyone watches together. It stops before 11:40, where a claim starts that we don't repeat (see the interview fact-check).
TOGETHER = dict(slug="jennifer-leonard", start=439, stop=699, title="Weeks of work, done in minutes",
    who="Jennifer Leonard was a new lawyer sorting boxes of paper by hand. Now she helps lawyers adapt to AI.",
    listen="What was the boring part of the job, and what did beginners learn from it?",
    ask="Beginners often learn by doing the boring work. If AI does that work, how should new people learn the job?")

STAR = "\u2605"
TABLES = [
 dict(n=1, name="Health", slug="natalie-pageler", start=1236, stop=1404, title="Same AI prediction, two very different choices",
    job="Children\u2019s doctor and chief information officer, Seattle Children\u2019s", note="She was at Stanford Medicine when we talked.",
    about="An AI predicts which families may miss a visit. One clinic books extra patients. Another calls to ask how it can help.",
    ask="Both clinics used the same prediction. What made one use fair and the other unfair?",
    path=["Studied engineering physics in college", "Went to medical school", "Got hooked on hospital computer systems while training to be a children\u2019s ICU doctor", "Now shapes safe AI for kids"],
    jobs=["registered-nurse", "medical-scribe", "pediatrician", "emergency-physician", "biomedical-engineer", "health-informatics-specialist"]),
 dict(n=2, name="Law and public life", slug="clarence-okoh", start=1085, stop=1277, title="Will a person ever read your application?",
    job="Civil rights lawyer, TechTonic Justice", note="",
    about="What AI may do with a job application before any person sees it, from sorting resumes to scoring video interviews.",
    ask="A company uses AI to sort job applications. What should it have to tell you?",
    path=["In 4th grade, wanted to be a Supreme Court justice or the head of NASA", "Joined AmeriCorps at home in Alabama after college", "Went to law school", "Now works on harmful AI in schools, courts and hiring"],
    jobs=["community-organizer", "journalist", "policy-analyst", "lawyer", "judge", "ai-auditor"]),
 dict(n=3, name="Money, people and learning", slug="kentaro-toyama", start=109, stop=236, title="Five students, one computer, five mice",
    job="Professor of Community Information, University of Michigan", note="",
    about="A clever idea let five children share one computer. It worked in tests, then ran into trouble in many schools.",
    ask="The computers worked. What else did those schools need, and whose job would that be?",
    path=["Studied physics, then computer science", "Did AI research at Microsoft", "Taught math in Ghana", "Helped start a Microsoft lab in India, and turned from machines to people"],
    jobs=["rideshare-driver", "bank-loan-officer", "high-school-teacher", "school-counselor", "financial-analyst", "economist"]),
 dict(n=4, name="Science and technology", slug="michael-zevin", start=1130, stop=1287, title="What volunteers spotted that the machine missed",
    job="Astronomer, Adler Planetarium in Chicago", note="",
    about="A detector that listens for black holes also picks up wind, cars and earthquakes. Volunteers help an AI sort out the noise.",
    ask="What are people still better at than AI in this project? Name another job where you would want both.",
    path=["Loved dinosaurs as a kid", "Studied astronomy and physics, with a minor in music", "Played music and taught at a planetarium", "Went back for a PhD. Now an astronomer at that same planetarium"],
    jobs=["project-manager", "software-developer", "information-security-analyst", "electrical-engineer", "computer-scientist", "astronomer"]),
 dict(n=5, name="Hands-on and creative work", slug=None, title="Which parts of a job can AI do?",
    about="You don\u2019t need a four-year degree for any of these. Pick one and look it up, or use this sign.",
    work={"electrician": "Puts in, tests and repairs wiring", "plumber": "Puts in and repairs pipes for water, gas and steam", "machinist": "Makes precise metal parts, from car pistons to science gear",
          "farm-equipment-mechanic": "Keeps tractors and harvesters running", "cartoonist": "Tells stories and explains ideas in pictures"},
    ask="Which parts of this job could AI help with? Which parts still need a person?",
    jobs=["electrician", "plumber", "machinist", "farm-equipment-mechanic", "cartoonist"]),
]

PLAN = [(5, "Start", "Students write their first answer (page 1 of the passport)."),
        (9, "Watch together", "Play one clip for everyone, then talk in pairs."),
        (24, "Three tables", "Groups visit three of the five tables, 8 minutes each."),
        (7, "Next step", "Students answer the first question again and pick a next step.")]
ROUND = ["Play the clip on the sign (2 to 4 minutes).", "Talk about the question together.", "Fill in one stop in your passport."]
OPENING = "Name a job you\u2019d like to know more about. Why that one?"
NEXT = [("One job to look up", "Find it in the career library."), ("One person to ask", "Who does this job, or knows someone who does?"), ("One thing to try", "A class, a club, a book or a visit.")]
FACTS = "Training and pay for 44 jobs: pathsofcuriosity.com/careers"
LICENSE = "Free to share and adapt for non-commercial use (CC BY-NC-SA 4.0)"
COPY = "\u00a9 2026 Paths of Curiosity in an AI World \u00b7 Created by Acadia & Alora Holve"

# subject, paragraphs. [Brackets] are for the school or library to fill in.
WHAT = ("Students will watch short clips from Paths of Curiosity in an AI World, a free podcast where students Acadia and Alora Holve ask experts how AI is changing their work. "
        "They will hear from a lawyer, a children\u2019s doctor, a professor and an astronomer, all on video, and look at jobs that don\u2019t need a four-year degree too.")
ASK = ["What is something you had to learn on the job?", "How has your work changed since you started?", "What did you want to be at my age?"]
EMAILS = [
 dict(name="1. Before the day: from a school", subject="Career Day at [school name] on [date]", body=[
    "Dear families,",
    "On [date], students in [grades or class] will take part in Career Day, [time] in [place].",
    WHAT,
    "There is nothing to buy and no account to make. The clips play on YouTube, and each student keeps a paper passport with their notes.",
    "Want to help at home? Let your student interview you before the day. Three questions to start with:", ASK,
    "Questions, or a concern about your student taking part? Write to me at [email or phone].",
    "[Your name]\n[Your title]"]),
 dict(name="2. Before the day: from a library", subject="Free Career Day for teens at [library name], [date]", body=[
    "Hello,",
    "Teens are invited to Career Day at [library name] on [date], from [start time] to [end time], in [room]. Drop in any time and stay as long as you like. It\u2019s free.",
    WHAT,
    "There is no account to make. The clips play on YouTube, and every visitor gets a paper passport to keep.",
    "Families are welcome too. Questions? Contact [name] at [email or phone].",
    "[Your name]\n[Library name]"]),
 dict(name="3. After the day: thank you", subject="Ask your student about Career Day", body=[
    "Dear families,",
    "Thank you for a good Career Day. Your student may have brought home a passport with a job to look up, a person to ask and one thing to try.",
    "Three easy ways to keep going:", [
     "Ask, \u201cWhich job surprised you, and why?\u201d",
     "Look up that job together. The free career library shows the work, the training and the pay: https://pathsofcuriosity.com/careers.html?src=email",
     "Listen to a full episode in the car. Start with the page for families, which also says what to know before you listen: https://pathsofcuriosity.com/families.html?src=email"],
    "[Your name]"]),
 dict(name="4. Two sentences for a newsletter or text", subject=None, body=[
    "Career Day is [date], [time], in [place]. Students will hear on video from people whose jobs AI is changing, then explore five tables of careers, including jobs that don\u2019t need a four-year degree."]),
]

# ---------- A sign for every other guest, to swap in at any table. Each one is also a page in teach/career-day/signs/ ----------
# Times are seconds of the YouTube video. "first" and "last" are words in the transcript where the clip starts or stops partway through an answer.
FIELDS = {1: "Health", 2: "Law and public life", 3: "Money, people and learning", 4: "Science and technology"}
def _s(slug, start, stop, title, job, about, ask, path, jobs, **more): return slug, dict(slug=slug, start=start, stop=stop, title=title, job=job, note="", about=about, ask=ask, path=path, jobs=jobs.split(), **more)
SIGNS = dict([
 _s("christopher-longhurst", 267, 462, "Can AI give doctors more time with patients?", "Children\u2019s doctor and CEO, Seattle Children\u2019s Hospital",
    "Computers made care safer, but they put doctors behind keyboards. AI that takes notes may bring back eye contact.",
    "Computers fixed one problem in hospitals and caused another. What new problem might AI note-taking cause?",
    ["Studied molecular biology", "Paused medical school to study computers in medicine", "Became a children\u2019s doctor and a tech leader", "Now runs a children\u2019s hospital"],
    "hospital-manager pediatrician registered-nurse medical-scribe health-informatics-specialist chief-information-officer"),
 _s("julia-adler-milstein", 329, 446, "Can people catch AI\u2019s mistakes?", "Professor and chief of clinical informatics, UCSF",
    "It\u2019s hard to catch a rare mistake in something that is usually right. Could a second AI check the first one?",
    "Think of a tool you trust because it is usually right. How would you notice the one time it was wrong?",
    ["Studied human biology in college", "Worked as a health care consultant", "Found out at a research job that she loved research", "Now studies how AI changes doctors\u2019 work"],
    "health-informatics-specialist management-consultant research-assistant policy-analyst college-professor medical-scribe"),
 _s("gabriel-wardi", 491, 688, "The AI that spots sepsis hours early", "Emergency and critical care doctor, UC San Diego",
    "Sepsis is a dangerous reaction to an infection, and it is easy to miss. An AI can warn doctors four to six hours early.",
    "The AI warns that a patient may get sepsis, but the patient looks fine to you. What do you do next?",
    ["Studied biomedical engineering", "A lab mate suggested medicine, so he volunteered in an emergency room", "Went to medical school", "Now leads emergency critical care and studies AI"],
    "emergency-physician medical-scribe registered-nurse biomedical-engineer health-informatics-specialist epidemiologist", last="passed away in the hospital or shortly after.", know="talks about patients dying"),
 _s("erin-holve", 673, 792, "Who does your health information belong to?", "Health services researcher",
    "Sharing health records could help doctors learn. It can also make companies money. And what you tell a chatbot may not be protected.",
    "Would you share your health information to help other patients? What if a company made money from it?",
    ["Earned two degrees at once: biology and Third World studies", "Moved from environmental science to public health", "Earned a PhD in public health", "Now works on the data behind health AI"],
    "epidemiologist policy-analyst health-informatics-specialist research-assistant hospital-manager information-security-analyst"),
 _s("mayank-goel", 530, 674, "What could your earbuds tell your doctor?", "Associate professor, Carnegie Mellon University",
    "Earbuds and watches can sense how you sit and move. His lab is testing if that could help children with hyperactivity, without a camera.",
    "Would you be OK with your earbuds telling a doctor how you move in class? What rules would you want first?",
    ["Studied computer science in India", "Earned a master\u2019s degree and a PhD in the U.S.", "His advisors worked on health, and he joined in", "Now talks to doctors more than to computer scientists"],
    "computer-scientist biomedical-engineer software-developer pediatrician electrical-engineer college-professor"),
 _s("nathan-wessler", 1527, 1650, "\u201cIf I did nothing wrong, what do I have to hide?\u201d", "Privacy lawyer, ACLU",
    "He hears this question a lot. His answer: everyone has parts of life they want to keep private.",
    "What is something you\u2019d keep private, even though there is nothing wrong with it? Who should be able to see it?",
    ["Studied political science", "Worked as a community organizer", "Went to law school, then worked for a judge", "Won a Supreme Court case on phone privacy"],
    "lawyer community-organizer judicial-law-clerk information-security-analyst judge journalist", last="that we don't want to broadcast."),
 _s("veena-dubal", 1193, 1407, "Same ride, different pay", "Law professor, UC Irvine",
    "Two drivers can be offered different pay for the same ride and never know why. She explains how that could happen.",
    "Two people do the same job at the same time. Is it ever fair to pay them different amounts?",
    ["Went to law school", "Worked as a public interest lawyer", "Came back to school for a PhD, unsure she\u2019d succeed, and finished", "Now studies gig workers and the apps that manage them"],
    "lawyer rideshare-driver college-professor policy-analyst community-organizer ethnographer", know="takes a strong view of gig companies"),
 _s("maura-grossman", 1553, 1696, "The AI judge and the broken earring", "Lawyer and computer science professor, University of Waterloo",
    "She bought earrings online for about $12, and one came broken. So she argued her case to an AI judge, and won $2.38.",
    "Which arguments would you let an AI judge decide? Which ones need a person?",
    ["Worked as a psychologist for close to a decade", "Went back to school to become a lawyer", "Millions of emails at work led her to AI", "Now helps courts use AI fairly"],
    "lawyer judge judicial-law-clerk clinical-psychologist ai-auditor information-security-analyst", last="probably worth about $2.38."),
 _s("ramesh-srinivasan", 1055, 1228, "Two students, two feeds, two realities", "Professor and author, UCLA",
    "Two people side by side on the same app can see worlds that don\u2019t overlap. He explains why that matters.",
    "Picture the feed of the person next to you. What is on yours that isn\u2019t on theirs, and who decided that?",
    ["Studied engineering and was a college radio DJ", "Worked at an AI startup in Amsterdam", "Traveled the Silk Road for six months", "Now a professor who asks who technology serves"],
    "college-professor journalist musician podcast-producer writer software-developer", last="overcomes boundaries and borders."),
 _s("jennifer-leonard", 439, 699, TOGETHER["title"], "Founder, Creative Lawyers", "As a new lawyer, she sorted boxes of paper by hand for weeks. AI can now do that work in minutes.",
    TOGETHER["ask"],
    ["Studied liberal arts, then went to law school", "Worked as a lawyer at a big firm, then for the city of Philadelphia", "Built a career program for law students", "Now helps lawyers adapt to AI"],
    "lawyer judicial-law-clerk school-counselor ai-auditor management-consultant judge"),
 _s("syon-bhanot", 535, 697, "Why the fruit is at eye level", "Economics professor, Swarthmore College",
    "People tend to pick what is right in front of them. A school cafeteria can use that to help students, or to sell more.",
    "Find one nudge in this room or on your phone. Who does it help: you, or the person who made it?",
    ["Was interested in foreign policy in college", "Worked in Kenya for a year, including at a refugee camp", "Found the study of decisions in graduate school", "Now tests ideas with governments around the world"],
    "economist financial-analyst bank-loan-officer college-professor ethnographer high-school-teacher"),
 _s("aaron-klein", 1777, 1905, "Why can car insurance ask, but a credit card can\u2019t?", "Economist, Brookings Institution",
    "Car insurance can charge teenage boys more than girls. A credit card company can\u2019t use gender at all.",
    "Should a company be able to charge you more for something you can\u2019t control? Make a rule that works for both.",
    ["Helped flip a vote to rebuild his high school", "Interned for a U.S. senator in college", "Studied economics and worked for the Senate", "Helped write new banking rules after the 2008 crisis"],
    "economist bank-loan-officer financial-analyst policy-analyst research-assistant community-organizer", first="A different example is driving."),
 _s("alex-rosenblat", 1081, 1201, "Can I have a copy of what I signed?", "Research director, The Markup & CalMatters",
    "She wanted a copy of her own signed hospital form. Getting it was much harder than it should have been.",
    "Think of the last time you tapped \u201cI accept.\u201d Could you have said no? What would a fair form look like?",
    ["Studied history, then sociology", "Rode more than 5,000 miles with gig drivers and wrote a book about it", "Worked at Uber for three years", "Now investigates AI and patient privacy"],
    "ethnographer journalist ai-auditor rideshare-driver writer information-security-analyst", know="mentions a child\u2019s minor surgery"),
 _s("jathan-sadowski", 2067, 2175, "Does this make my life better?", "Associate professor, Monash University",
    "He borrows a tidying-up trick. Hold up each technology, and ask if it makes your life, or society, better.",
    "Pick a technology you use every day and give it his test. What should happen if the answer is no?",
    ["Studied chemistry and worked in a lab", "One philosophy class changed his major", "Earned a PhD in science and technology studies", "Now teaches computer science students to question tech"],
    "college-professor farm-equipment-mechanic farmer chemical-engineer writer podcast-producer", first="This is where the Luddite comes in as a role model.", last="does this make society better off?\u201d"),
 _s("berkeley-dietvorst", 759, 996, "The AI says skip your dream school. Now what?", "Marketing professor, University of Chicago",
    "An AI may be better than you at guessing your chances. It can\u2019t tell you what those chances are worth to you.",
    "The AI says you have a 5% chance of getting into your dream school. Would you apply? What do you know that it doesn\u2019t?",
    ["Studied finance, since investing is about prediction", "Took classes on how people decide, just by chance", "Earned a PhD in how people make decisions", "Now studies when people trust AI"],
    "college-professor financial-analyst economist school-counselor research-assistant management-consultant"),
 _s("daniel-whiteson", 824, 1021, "The discovery that wasn\u2019t", "Physics professor, UC Irvine",
    "A student brought him data that looked just like a new particle. Six months of checking later, they learned it was luck.",
    "Why did the team keep half of the data closed until the end? What could have gone wrong if they hadn\u2019t?",
    ["Grew up in Los Alamos, with a working physicist as his teacher", "Studied physics and computer science", "Tried two kinds of lab work, then kept looking", "Now hunts for new particles and writes books"],
    "physicist writer cartoonist podcast-producer software-developer college-professor"),
 _s("artemis-spyrou", 669, 859, "Where did the elements come from?", "Physics professor, Michigan State University",
    "At first the universe was nearly all hydrogen and helium. Stars made more elements, up to iron. The rest is still a puzzle.",
    "Your blood has iron in it. Trace that iron back as far as you can. Where does the story start?",
    ["Planned to teach high school", "Studied physics in Greece, and found her topic near the end", "Earned a PhD in physics", "Now copies the inside of stars in a lab"],
    "physicist high-school-teacher college-professor chemical-engineer machinist electrical-engineer"),
 _s("brian-oshea", 279, 393, "How do you fit a universe in a computer?", "Professor, Michigan State University",
    "No computer can track every star. So he has to choose what to put in and what to leave out.",
    "Say you built a computer model of a school lunch line. What would you include, and what would you leave out?",
    ["Started college in electrical engineering", "One physics class changed his major", "Offered to work for free at a supercomputer center", "Now builds virtual universes"],
    "astronomer software-developer electrical-engineer physicist research-assistant computer-scientist"),
 _s("noah-kurinsky", 862, 992, "A great explanation, and a wrong answer", "Senior scientist, SLAC National Accelerator Laboratory",
    "AI helps him look for dark matter. It also gave him an answer that sounded great and broke a law of physics.",
    "The AI was wrong, but its explanation sounded great. How could you catch that in a subject you are still learning?",
    ["Didn\u2019t finish his high school research project, but loved research", "Learned to code instead of taking more French", "Got obsessed with dark matter in graduate school", "Now builds sensors to search for it"],
    "physicist machinist electrical-engineer software-developer computer-scientist project-manager"),
 _s("shohini-ghose", 2059, 2178, "Do you need a PhD to work in quantum?", "Professor of physics and computer science, Wilfrid Laurier University",
    "No. She says building a quantum computer also takes project managers, and people who know electrical work and plumbing.",
    "Pick a new kind of technology. What jobs does it need besides scientists?",
    ["Grew up in India, loving puzzles and mysteries", "Studied physics and math, and tried quantum research one summer", "Earned a PhD as quantum computing took off", "Now a professor who also helps more women join science"],
    "physicist project-manager electrician plumber electrical-engineer computer-scientist", last="are direct pathways into this sector."),
])

# ---------- The second career day: every guest is new ----------
def _t(n, slug, jobs=None): return dict(SIGNS[slug], n=n, name=FIELDS[n], jobs=jobs.split() if jobs else SIGNS[slug]["jobs"])
TABLES2 = [
 _t(1, "julia-adler-milstein", "health-informatics-specialist hospital-manager chief-information-officer management-consultant research-assistant epidemiologist"),
 _t(2, "maura-grossman"), _t(3, "syon-bhanot"), _t(4, "shohini-ghose"),
 dict(n=5, name="No four-year degree needed", slug=None, title=TABLES[4]["title"], about=TABLES[4]["about"], ask=TABLES[4]["ask"],
    work={"registered-nurse": "Gives medicine, watches for changes and teaches patients", "medical-scribe": "Turns what doctors and patients say into clear records", "community-organizer": "Brings neighbors together to change something",
          "farmer": "Raises crops or animals, and runs the business", "musician": "Plays, writes, records or teaches music"}, train={"musician": "No set requirement. Some study music in college"},
    jobs=["registered-nurse", "medical-scribe", "community-organizer", "farmer", "musician"]),
]
DAYS = {
 1: dict(pre="", label="Career Day in a Box", zip="Career_Day_in_a_Box", together=TOGETHER, tables=TABLES, opening=OPENING, stuck="a job you saw this week is a fine answer",
    hear=[("A children\u2019s doctor", "who studied engineering first"), ("A civil rights lawyer", "who checks how AI treats people"), ("An astronomer", "who played music before his PhD"), ("A computer scientist", "who found that people matter more")],
    words="\u201cDiscovery\u201d means finding out everything you can about a court case before it starts.\n\n", follow="did you ever learn something from a boring job?",
    know="the clip at table 2 talks about unfair treatment by race, gender and disability.", people="a lawyer, a children\u2019s doctor, a professor and an astronomer"),
 2: dict(pre="Day_2_", label="Career Day in a Box: Day 2", zip="Career_Day_in_a_Box_Day_2", tables=TABLES2,
    together=dict(SIGNS["berkeley-dietvorst"], who="Berkeley Dietvorst studies when people trust AI to help them choose, and when they don\u2019t.", listen="What can the AI tell you? What can only you decide?"),
    opening="What matters most to you in a job? Name two things.", stuck="being outdoors, helping people and good pay are all fine answers",
    hear=[("A lawyer", "who was a psychologist first"), ("An economist", "who studies why we choose what we choose"), ("A physicist", "who works on quantum computers"), ("A health researcher", "who asks who checks the AI")],
    words="", follow="what would change your mind?", know="", people="an economist, a lawyer, a physicist and two professors who study how people use AI"),
}
