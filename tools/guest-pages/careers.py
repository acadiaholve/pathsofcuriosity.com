"""The career library: careers.html and one page per job in careers/.

Every job here is one a guest has done, or one that came up in an interview.
  onet    O*NET code for pay, schooling and outlook (None when the Labor Department has no matching job)
  school  how much school it usually takes: a key of SCHOOL below
  what    one or two plain sentences; day = things you might do; paths = ways in, shortest first
  quotes  (guest slug, words, optional lead-in). Words must be exactly what the transcript says:
          the build finds each one, adds its time, and stops if it can't.
  ai      same as quotes, shown under "What AI is changing"; or plain text without a guest
  try_    something to do this month; note = anything a reader should know about the figures
Duties and training come from My Next Move and O*NET OnLine (U.S. Department of Labor), checked Dec 25, 2026.
Pay, schooling and outlook are in career_facts.json: run fetch_career_facts.py once a year, then the build.
"""
import hashlib, html, json, pathlib, re, sys
import connect, started
from guest_quotes import said
from quote_times import link
from job_games import GAMES
from game_notes import note as game_note
from site_data import SERIES, NEXT, NEXT_YEAR, released_next_guests
HERE = pathlib.Path(__file__).resolve().parent
e = html.escape

SCHOOL = {
    "none": "No four-year degree needed",
    "some": "Four-year degree not always needed",
    "college": "Four-year degree",
    "grad": "School after college",
}
FIELDS = {
    "health": ("Health", 1), "law": ("Law and public life", 2), "people": ("Money, people and learning", 3),
    "science": ("Science and technology", 4), "trades": ("Trades and hands-on work", None), "arts": ("Arts and media", None),
}
CAREERS = []
def job(slug, name, field, onet, school, what, day, paths, quotes, try_, ai=None, note=None, guests=(), edu=None):
    CAREERS.append(dict(slug=slug, name=name, field=field, onet=onet, school=school, what=what, day=day, paths=paths,
                        quotes=quotes, ai=ai, try_=try_, note=note, more_guests=guests, edu=edu))

L, AM, WA, PA, HO, GO = "christopher-longhurst", "julia-adler-milstein", "gabriel-wardi", "natalie-pageler", "erin-holve", "mayank-goel"
WE, DU, GR, SR, OK, LE = "nathan-wessler", "veena-dubal", "maura-grossman", "ramesh-srinivasan", "clarence-okoh", "jennifer-leonard"
BH, KL, RO, SA, TO, DI = "syon-bhanot", "aaron-klein", "alex-rosenblat", "jathan-sadowski", "kentaro-toyama", "berkeley-dietvorst"
WH, SP, ZE, OS, KU, GH = "daniel-whiteson", "artemis-spyrou", "michael-zevin", "brian-oshea", "noah-kurinsky", "shohini-ghose"

KEYBOARD = "The reality is that doctors spend more time in front of keyboards, and nurses spend more time in front of keyboards, than they used to."
QUANTUM_TRADES = "building a quantum computer also needs things like electrical work and plumbing, which don't seem like they'd be quantum, but if those are trades you have experience in, they are absolutely useful."

# ---------- Health ----------
job("registered-nurse", "Registered nurse", "health", "29-1141.00", "none",
    "Nurses care for patients hour by hour. They give medicine, watch for changes and explain what happens next.",
    ["Check vital signs and record how a patient is doing", "Give medicines and watch for side effects", "Teach patients and families how to manage an illness at home"],
    [("Two-year route", "Earn an associate\u2019s degree in nursing at a community college, or a diploma from an approved nursing program, then get your license."),
     ("Four-year route", "Earn a bachelor\u2019s degree in nursing, then get the same license."),
     ("Later on", "A master\u2019s degree opens jobs in management, research and teaching, or as a nurse practitioner.")],
    [(L, "You can go into medical school, veterinary school, or nursing school and help with healthcare.")],
    "Ask a hospital near you about volunteer programs for teens, and find out which community colleges near you offer nursing.",
    ai=(L, KEYBOARD, "Hospitals hope AI note-takers can ease this:"), guests=(PA,), edu="Two-year nursing degree, nursing diploma or bachelor\u2019s degree")
job("medical-scribe", "Medical scribe", "health", "31-9094.00", "none",
    "Scribes and transcriptionists turn what doctors and patients say into clear medical records.",
    ["Listen to visits or recordings and write them up", "Catch mistakes and missing details", "Learn medical words quickly"],
    [("Certificate", "Most transcriptionists finish a one-year certificate program or an associate\u2019s degree."),
     ("A step toward medicine", "Some college students have worked as scribes in emergency departments before medical school.")],
    [], "Ask a friend to describe their day for two minutes while you take notes. Then have an AI tool summarize the same words. What did each of you miss?",
    ai=(WA, "I also think there are probably a lot of former undergraduates now in medical school who are very sad, because they were human scribes in the emergency department and can no longer do that with the ambient AI systems.", "This job is changing fast, and it can still be a first look at medicine. Ask what it can lead to."),
    note="The pay and outlook are for medical transcriptionists, the closest job the Labor Department tracks.")
job("pediatrician", "Pediatrician", "health", "29-1221.00", "grad",
    "Pediatricians are doctors for babies, children and teens. They treat illness and help kids stay well.",
    ["Do checkups and track how a child is growing", "Diagnose and treat illness", "Work with the whole family on a plan"],
    [("The long route", "After college, pediatricians finish four years of medical school and three years of residency. Some train further in a specialty."),
     ("Any major can work", "Dr. Pageler studied engineering physics before medical school.")],
    [(PA, "I really found that I love that balance between doing direct patient care, having that meaningful engagement with children and families, and then going to the bigger system level and trying to improve how all pediatricians can provide care.")],
    "Babysit, coach or tutor younger kids, and notice what helps a nervous child relax.",
    ai=(L, "The ability to take an AI recording and have it smartly transcribe, not just word for word, but actually put together an intelligent clinician note, saves the doctor that time at the keyboard."))
job("emergency-physician", "Emergency physician", "health", "29-1214.00", "grad",
    "Emergency physicians treat whoever comes through the door, and decide quickly who needs help first.",
    ["Examine patients and order tests", "Decide which cases can\u2019t wait", "Lead a team when someone\u2019s life is at risk"],
    [("The long route", "College, then four years of medical school, then a residency in emergency medicine. Every state requires a license."),
     ("Where Dr. Wardi started", "As a college student he volunteered in an Atlanta emergency department, handing out blankets and answering questions.")],
    [(WA, "It's really fast, and there's a chaos to it that makes sense, but only after people see it for quite some time."),
     (WA, "I didn't know anyone who worked in a hospital. I just asked to volunteer there, and it worked out quite well.")],
    "Take a first aid and CPR class. Then ask a local hospital about volunteering.",
    ai=(WA, "I think we're probably going to start to see chatbots powered by large language models being used to help triage people, potentially even before they show up to the emergency department."))
job("health-informatics-specialist", "Health informatics specialist", "health", "15-1211.01", "college",
    "Informatics specialists make a hospital\u2019s technology work for the people who use it.",
    ["Redesign the screens nurses and doctors use", "Test new software before it reaches patients", "Protect the privacy of health records"],
    [("From nursing", "Many start as nurses with a bachelor\u2019s degree and move into technology after some experience."),
     ("From medicine", "Doctors can now specialize in it. The first board exams were in 2013."),
     ("Add a degree", "Dr. Longhurst earned a master\u2019s in medical informatics during medical school.")],
    [(L, "Medical informatics is the intersection of information technology and healthcare delivery."),
     (PA, "But if I try to make it easier for clinicians to practice, I can affect multiple patients and families at a time.")],
    "Pick an app you find annoying. Draw a version of one screen that would save people time.",
    ai="AI tools need people who check that they are safe and useful before a hospital relies on them. Dr. Adler-Milstein leads that kind of work at UCSF.", guests=(AM,))
job("hospital-manager", "Hospital and clinic manager", "health", "11-9111.00", "college",
    "Managers keep a hospital, clinic or department running, from hiring to budgets to patient safety.",
    ["Plan budgets and staff", "Follow health care laws as they change", "Solve problems between departments"],
    [("Four-year route", "Most managers have a bachelor\u2019s degree. Some jobs ask for a master\u2019s."),
     ("From patient care", "Some start as nurses or doctors and move into leadership. Dr. Longhurst is a pediatrician who now runs a children\u2019s hospital.")],
    [(L, "As I think about the future and how we want to impact care, we have to be in the community, so partnering with those clinicians in the community is critical.")],
    "Lead something small, like a club budget or a fundraiser, and keep track of what worked and what you’d change.",
    note="The figures cover all health services managers. Chief executives of large hospitals are a small group at the very top.")
job("chief-information-officer", "Chief information officer", "health", "11-3021.00", "college",
    "A chief information officer, or CIO, is in charge of an organization\u2019s technology and data.",
    ["Choose which systems to buy or build", "Keep data safe", "Meet with every department to learn what they need"],
    [("Work your way up", "IT managers usually have a college degree, often in computing, plus years in a job such as systems analyst or programmer."),
     ("From another field", "Dr. Pageler was a children\u2019s critical care doctor before she moved into technology leadership.")],
    [(PA, "I would be surprised to see how much of my time has been about shaping systems and helping to influence how healthcare is practiced")],
    "Offer to help at your school or library\u2019s tech desk, and notice which problems keep coming back.",
    note="The figures cover all computer and information systems managers, in every industry.")
job("epidemiologist", "Epidemiologist", "health", "19-1041.00", "grad",
    "Epidemiologists are disease detectives. They work out how and why illness spreads, and how to stop it.",
    ["Collect and study health data", "Interview people during an outbreak", "Explain findings to leaders and the public"],
    [("The usual route", "Most enter with a master\u2019s degree in public health.")],
    [(HO, "I would encourage any of your listeners who find themselves drawn to big, messy questions, things that are not going to get solved in a day and are not easy: take heart.")],
    "Look up your county health department\u2019s data on flu or another illness. What pattern do you see?")
job("biomedical-engineer", "Biomedical engineer", "health", "17-2031.00", "college",
    "Biomedical engineers design things that help people heal, from artificial joints to devices that spot illness early.",
    ["Design and test medical devices", "Work with doctors on what patients need", "Check that equipment is safe"],
    [("Four-year route", "Earn a bachelor\u2019s degree in biomedical engineering, or in another kind of engineering with biology classes."),
     ("It can lead elsewhere", "Dr. Wardi studied it at Georgia Tech, then chose medicine.")],
    [(GO, "I often say I talk more to doctors at this point than to computer scientists, which is interesting but also weird.", "He builds health tools that run on phones and watches:"),
     (WA, "I was a biomedical engineer and did a lot of signal processing.")],
    "Pick an everyday health problem and sketch a device that could help. Ask one person who has the problem what you missed.")

# ---------- Law and public life ----------
job("community-organizer", "Community organizer", "law", None, "none",
    "Organizers bring people together to change something, from a school rule to a national law.",
    ["Talk with people about what matters to them", "Plan meetings, calls and rallies", "Help people contact their elected officials"],
    [("Start now", "You don\u2019t need a degree to begin. Volunteering on a campaign or a local issue is how many people learn."),
     ("Where it can lead", "Mr. Wessler was a field organizer before he went to law school.")],
    [(WE, "There are also ways to be an organizer or political activist on these issues that don't require a law degree or any advanced degree."),
     (WE, "My job was to go out and organize ordinary people to contact their elected officials on key issues around free speech, civil rights, civil liberties, and other kinds of rights violations.")],
    "Pick one rule at school you\u2019d change. Find ten people who agree and ask who has the power to change it.",
    note="The Labor Department doesn\u2019t track pay for organizers.", guests=(KL, OK), edu="No set requirement")
job("lawyer", "Lawyer", "law", "23-1011.00", "grad",
    "Lawyers explain the law, solve disputes and speak for their clients. Most spend far more time writing than in court.",
    ["Research past cases and laws", "Write briefs, contracts and letters", "Advise clients, and sometimes argue in court"],
    [("The route", "Finish college in any major, then three years of law school, then pass your state\u2019s bar exam."),
     ("Try the field first", "Mr. Wessler worked as an organizer first, and Dr. Grossman was a psychologist first.")],
    [(WE, "Most of my work is legal research, writing, and talking to people."),
     (OK, "A lot of my work is about using the law as a tool to protect our communities against harmful uses of artificial intelligence.")],
    "Sit in on a real court session. Most are open to the public. Or join mock trial or debate.",
    ai=(DU, "Firms won't hire as many first- and second-year associates, because they can rely on machine learning systems to do document review or write basic memos.", "Dr. Dubal expects a dip in hiring, then a recovery once firms see they still need to train people:"), guests=(LE, GR))
job("judge", "Judge", "law", "23-1023.00", "grad",
    "Judges run hearings and trials, make sure they are fair, and decide what the law means for the case in front of them.",
    ["Read what both sides wrote", "Listen, ask questions and keep the hearing fair", "Explain decisions in writing"],
    [("The usual route", "Law school, a license and years of work as a lawyer. Some judges are elected and others are appointed.")],
    [(GR, "I probably would have become a judge, because it's similar to being a psychologist and similar to being a lawyer; it combines both.", "On what she\u2019d do if she started over:")],
    "Next time two friends disagree, hear both sides fully, then write down a fair answer and your reason for it.",
    ai=(GR, "Now, how is that judge supposed to have any idea whether that tape is real?", "Judges now have to ask whether a recording is a deepfake:"))
job("judicial-law-clerk", "Judicial law clerk", "law", "23-1012.00", "grad",
    "Law clerks help a judge prepare. They read the case, research the law and draft parts of decisions.",
    ["Research the law behind a case", "Write memos for the judge", "Proofread opinions"],
    [("The route", "Clerks are usually recent law school graduates. Many do it for a year or two, then work as lawyers.")],
    [(WE, "After I graduated from law school, I clerked for a judge for a year, and then I came to the ACLU on a one-year fellowship working on exactly those issues.")],
    "Read one short Supreme Court summary and explain in three sentences who won and why.", guests=(LE,))
job("policy-analyst", "Policy analyst", "law", "19-3094.00", "college",
    "Policy analysts study a problem, compare ways to fix it and advise the people who write the rules.",
    ["Read research and proposed laws", "Compare what each choice would cost and change", "Write short, clear briefs"],
    [("Start with an internship", "Mr. Klein interned in the U.S. Senate during college."),
     ("College, then maybe more", "He found that the Senate job he wanted took a graduate degree or many years of working his way up.")],
    [(L, "You can help from a public policy and legislative standpoint, at the state or federal level."),
     (AM, "But a lot of people are interested in adjacent areas, like going to work for think tanks, or even for state or federal government.")],
    "Find one bill in your state on AI or phones in schools. Write a half page: who it helps, who it hurts, what you\u2019d change.",
    note="The pay and outlook are for political scientists, a small group and the closest job the Labor Department tracks. Pay in a state office or a nonprofit can be quite different.",
    guests=(KL, OK, HO), edu="Usually college, and sometimes graduate school")
job("ai-auditor", "AI auditor", "law", None, "some",
    "AI auditors check what an AI system produces and whether it is right, fair and safe. The job is so new that few people have the title.",
    ["Check AI answers against the source", "Test whether a tool treats groups of people differently", "Report problems in plain language"],
    [("No set route yet", "People come from law, journalism, computing and research. What they share is careful checking.")],
    [(LE, "AI auditors, who go in and verify the outputs of AI, almost like fact-checkers", "On new jobs she expects to see:"),
     (RO, "auditing these intake systems and asking, \"When it says you can restrict how your data will be used or shared, how do you actually do that?\"", "On her own project, which audits the forms patients sign:")],
    "Ask an AI tool ten questions you already know the answers to. Score it, and look for a pattern in what it gets wrong.",
    note="The Labor Department doesn\u2019t track this job yet.", guests=(OK, GR), edu="No set requirement yet")
job("journalist", "Journalist", "arts", "27-3023.00", "some",
    "Journalists find out what is true and tell people about it, in writing, sound, pictures or video.",
    ["Interview people and check what they say", "Dig through records and data", "Write or record a story on deadline"],
    [("Build a body of work", "Student papers, podcasts and local news count. Some reporters freelance, story by story."),
     ("Four-year route", "Employers often prefer a bachelor\u2019s degree in journalism or communications, plus internships.")],
    [(SR, "I think journalists are so, so important, more than ever now, especially with the threats to journalism tied to big tech, and the threat of AI replacing journalists."),
     (RO, "Academics have their ways of establishing what a fact is, what a good analysis is, and how to cite people, and journalists have theirs.")],
    "Write one story for your school paper that needs three sources. Call or meet at least one of them.")
job("clinical-psychologist", "Clinical psychologist", "health", "19-3033.00", "grad",
    "Clinical psychologists help people understand and work through what they think and feel.",
    ["Listen to clients, week after week", "Use interviews and tests to understand a problem", "Plan treatment and track how it is going"],
    [("The route", "A graduate degree in psychology, usually a doctorate, and a license for most jobs."),
     ("You can change your mind", "Dr. Grossman did this work for close to a decade, then went to law school.")],
    [(GR, "To be a really good clinical psychologist, you have to be a really good listener.")],
    "In your next real conversation, try only listening and asking questions for ten minutes. Was it hard?")

# ---------- Money, people and learning ----------
job("rideshare-driver", "Rideshare or taxi driver", "people", "53-3054.00", "none",
    "Drivers take people where they need to go. App drivers use their own cars and choose their hours, but the app sets much of the rest.",
    ["Pick up riders and find the best route", "Keep the car clean, safe and running", "Track costs such as gas and insurance"],
    [("Getting started", "You need a driver\u2019s license. Some places also ask for a taxi or limousine license.")],
    [(RO, "For some people, it was a full-time job, and some came out of the transportation industry already."),
     (DU, "you subtract your expenses: insurance costs, gas, vehicle depreciation.", "On working out what you really earned:")],
    "Do the math on one trip: the fare, minus the company\u2019s share, gas and wear on the car. What is the hourly pay?",
    ai=(DU, "For an Uber driver, for example, how much they earn from hour to hour is unknowable to them.", "Apps decide what each driver is offered:"),
    note="The figures are for taxi drivers. App drivers pay their own costs, so what they keep can be lower.", edu="No school requirement")
job("bank-loan-officer", "Loan officer", "people", "13-2072.00", "some",
    "Loan officers help people and businesses borrow money, and decide whether a loan makes sense.",
    ["Meet with people who want a loan", "Check income, debts and credit", "Explain the terms in plain words"],
    [("Start at the front", "Loan clerks and interviewers typically need a high school diploma and learn on the job."),
     ("Four-year route", "Loan officers typically have a bachelor\u2019s degree in business or finance.")],
    [(KL, "The banker looked at you and decided whether they liked you, and whether they knew you.", "On how loans worked before computers:")],
    "Ask an adult you trust how they got their first loan or credit card, and what they wish they\u2019d known.",
    ai="Computers now do much of the scoring. Mr. Klein\u2019s episode asks whether that makes lending fairer.")
job("research-assistant", "Research assistant", "people", "19-4061.00", "college",
    "Research assistants help a scientist or research team collect information, clean it up and make sense of it.",
    ["Run surveys or interviews", "Organize data and check it for errors", "Make charts and help write reports"],
    [("In college", "Many professors take on students. Dr. O\u2019Shea walked up to one after a talk and offered to help."),
     ("After college", "Most full-time jobs ask for a bachelor\u2019s degree.")],
    [(AM, "I was a research assistant, just an entry-level position, but I was like, \"Oh, I really love research.\"")],
    "Email a teacher or a local professor whose work you like and ask one good question about it.",
    ai=(KL, "AI is doing research assistants' jobs in ways that will make senior people like me need research assistants less."), guests=(OS,))
job("high-school-teacher", "High school teacher", "people", "25-2031.00", "college",
    "High school teachers help students learn one subject well, and get ready for what comes next.",
    ["Plan lessons and teach several classes", "Grade work and give feedback", "Coach, advise clubs or meet with families"],
    [("Four-year route", "Earn a bachelor\u2019s degree and get certified by your state to teach in public schools.")],
    [(WH, "So, like many people, my story starts with, \"I had a great teacher in high school in this subject.\""),
     (SP, "So I was thinking maybe I'd go to college, study either math or physics, and become a high school teacher.")],
    "Tutor someone in your best subject. Notice the moment they get it, and what you said just before.",
    ai="Dr. Sadowski describes schools that use AI as the main teacher. Listen to his episode for why that worries him.", guests=(SA,))
job("school-counselor", "School or career counselor", "people", "21-1012.00", "grad",
    "Counselors help people through school, choose a next step and get past what is in the way.",
    ["Meet with students one on one", "Help with classes, college and job plans", "Step in when a student is in crisis"],
    [("The usual route", "School counselors typically need a master\u2019s degree in school counseling and a state license.")],
    [],
    "Ask your own counselor what a normal Tuesday looks like.",
    ai="New jobs are appearing quickly, so counselors have to keep learning too.", guests=(LE,))
job("college-professor", "College professor", "people", "25-1054.00", "grad",
    "Professors teach, and most also do research, write and guide younger scholars. More than half of our guests teach at a university.",
    ["Teach classes and mentor students", "Run research projects and apply for money to fund them", "Write papers and books"],
    [("The usual route", "A PhD in your subject. Some community colleges hire with a master\u2019s degree."),
     ("Law is different", "Most law professors have a law degree. Dr. Dubal has both a law degree and a PhD.")],
    [(WH, "I was taught physics, and I was taught how to do research, but a big part of my job is teaching, and nobody ever taught me how to teach."),
     (GH, "There are generally three aspects to this kind of career.", "Research, teaching and service to the community:")],
    "Pick a topic you know well and teach it in five minutes to someone who doesn\u2019t.",
    note="The figures are for physics professors, one of the most common jobs among our guests. Pay differs by subject and college.",
    guests=(DU, BH, SA, TO, DI, SR, GO, SP, OS, AM, GR))
job("economist", "Economist", "people", "19-3011.00", "grad",
    "Economists study how people, companies and countries make choices when they can\u2019t have everything.",
    ["Study data to test an idea", "Run experiments or surveys", "Explain to leaders what a policy might do"],
    [("Start with college", "A bachelor\u2019s degree can lead to some first jobs, especially in government."),
     ("The usual route", "Most economist jobs ask for a master\u2019s degree or a PhD.")],
    [(KL, "My time in college also showed me that my mathematical skills would be best used through the tools and framework of economics"),
     (BH, "The vast majority of what you're doing isn't that exciting, but the exciting moments can be really great.")],
    "For a week, write down one choice you made each day and what nudged you: price, time, friends or habit.",
    ai=(BH, "I'm seeing the ways it can replace pretty high-level coding for data analysis."))
job("ethnographer", "Ethnographer or sociologist", "people", "19-3041.00", "grad",
    "Ethnographers learn how people live and work by spending time with them. Sociologists study groups and how society works.",
    ["Interview people where they live and work", "Look for patterns across many stories", "Write reports, articles or books"],
    [("Start with college", "A bachelor\u2019s in sociology can lead to jobs in social services, education or public policy."),
     ("The usual route", "Research jobs mostly ask for a master\u2019s degree or a PhD.")],
    [(RO, "I'm an ethnographer, which is someone who immerses themselves in different areas to experience them firsthand and to have touchpoints with people who are experiencing similar things.")],
    "Spend an hour watching how people use one place, such as a bus stop or lunchroom. What surprised you?", guests=(SR,))
job("financial-analyst", "Financial analyst", "people", "13-2051.00", "college",
    "Financial analysts study companies and markets, then advise people and businesses on where to put their money.",
    ["Read a company\u2019s financial records", "Build models of what might happen next", "Explain a recommendation"],
    [("Four-year route", "A college degree is usually a must, often in finance, economics or math."),
     ("Later on", "Some earn a business degree or become a Chartered Financial Analyst.")],
    [(DI, "What I thought was really cool about investing was that you could predict which investments were going to go up in value and which were going to go down, and that would help you decide what to invest in.")],
    "Pick three companies you know. Guess how each will do over the next month, then check. What did you learn?", edu="Bachelor\u2019s degree")
job("management-consultant", "Management consultant", "people", "13-1111.00", "college",
    "Consultants are hired to look at a problem inside an organization with fresh eyes and suggest a fix.",
    ["Interview staff and study data", "Find where time or money is lost", "Present a plan to leaders"],
    [("Four-year route", "Most first jobs ask for a bachelor\u2019s degree in almost any subject. Some positions ask for a business degree later.")],
    [(AM, "My career started in management consulting, again partly because I just didn't really know what was out there."),
     (AM, "It was a really helpful way to understand the players in healthcare")],
    "Watch how your school lunch line works. Time it, then suggest one change to whoever runs it.")

# ---------- Science and technology ----------
job("project-manager", "Project manager", "science", "13-1082.00", "some",
    "Project managers keep a team on track so that something big gets finished on time and on budget.",
    ["Break a big goal into steps", "Track time, money and problems", "Keep everyone talking to each other"],
    [("Work your way in", "Some jobs ask for a high school diploma or an associate\u2019s degree plus experience leading projects. Project coordinator is a common first job."),
     ("Four-year route", "Many positions ask for a bachelor\u2019s degree and time in the industry.")],
    [(GH, "the quantum industry will involve a lot of different skill sets, like project management.", "You don\u2019t need a physics PhD to work in quantum computing:")],
    "Run one group project with a shared list of who does what by when.")
job("software-developer", "Software developer", "science", "15-1252.00", "college",
    "Software developers design and build the programs behind apps, games, websites and machines.",
    ["Find out what users need", "Write and test code, often with AI helping", "Fix what breaks"],
    [("Four-year route", "Developers usually have a bachelor\u2019s degree in computer science or a related subject."),
     ("Show your work", "You can start building now. Projects you can show help whichever route you take.")],
    [(OS, "Learning to program, regardless of what programming language you use, is a way to develop that intuition, and it's the only way to understand how computers work.")],
    "Build one small thing that solves a problem you have. Use AI if you like, but explain every line to someone.",
    ai=(KL, "People used to want somebody who could write computer code. Now they want somebody who can instruct an AI to write it.", "Our guests don\u2019t all agree here. Mr. Okoh says companies that fired coders have had to hire thousands back. Mr. Klein sees the job itself changing:"), guests=(OK,))
job("information-security-analyst", "Information security analyst", "science", "15-1212.00", "college",
    "Security analysts protect computers, networks and private information from people trying to break in.",
    ["Watch for signs of an attack", "Test a system by trying to break into it, with permission", "Plan what to do if something goes wrong"],
    [("Four-year route", "Analysts typically have a bachelor\u2019s degree in computer science or a related subject."),
     ("Newer routes", "Special training programs are appearing as the field grows.")],
    [(WE, "there are many really smart people with computer science degrees and engineering backgrounds working on those protections at a technical level.", "On keeping messages private:")],
    "Turn on two-step sign-in for your main accounts, then help a family member do the same.", guests=(KL,))
job("computer-scientist", "Computer scientist", "science", "15-1221.00", "grad",
    "Computer scientists invent new ways for computers to work, and new uses for the ones we have.",
    ["Come up with ideas and test them", "Build early versions with a team", "Share results with other scientists"],
    [("With a bachelor\u2019s", "It may be enough for some federal government jobs."),
     ("The usual route", "Most research jobs ask for a master\u2019s degree or a PhD.")],
    [(GO, "I think they'll see me brainstorming a lot of new ideas with my students and talking to my collaborators."),
     (TO, "I used to do research developing artificial intelligence and other digital technologies.")],
    "List three things a phone can sense, such as sound or motion. What health problem could one of them help spot?",
    ai=(DU, "We're already seeing computer scientists not getting hired right out of college. But the reality is that in a few years, these same companies are going to realize that if they don't train computer scientists, they won't have the next generation of computer scientists."), guests=(GR, GH))
job("electrical-engineer", "Electrical engineer", "science", "17-2071.00", "college",
    "Electrical engineers design things that run on electricity, from tiny sensors to the power grid.",
    ["Design circuits and test them", "Work out why something failed", "Work with technicians who build and install it"],
    [("Two-year start", "Engineering technicians build and test equipment, often with an associate\u2019s degree."),
     ("Four-year route", "Engineers need a bachelor\u2019s degree in the field.")],
    [(KU, "Then there are aspects of it that are almost straight-up electrical engineering.", "On building dark matter detectors:"),
     (OS, "I actually started college as an electrical engineer, and I really enjoyed that.")],
    "Take apart something broken and unplugged, with permission, and draw what connects to what.")
job("chemical-engineer", "Chemical engineer", "science", "17-2041.00", "college",
    "Chemical engineers turn chemistry into things we use, such as medicine, fuel, food and plastics.",
    ["Design a process and make it safe", "Test it small, then make it big", "Fix problems in a plant"],
    [("Four-year route", "Engineers need a bachelor\u2019s degree in chemical engineering. Internships help a lot.")],
    [(SA, "maybe I'd be working as a chemical engineer somewhere, in a lab every day, with a totally different life than I have now.", "If one philosophy class hadn\u2019t changed his plans:")],
    "Look at a label at home and find out what one ingredient does and how it\u2019s made.")
job("physicist", "Physicist", "science", "19-2012.00", "grad",
    "Physicists ask how the universe works, from particles too small to see up to whole galaxies.",
    ["Write programs and analyze data", "Build equipment, or work out theory", "Look for questions you can answer in a few years"],
    [("The route", "Research jobs need a PhD. A master\u2019s degree is enough for most physics jobs in manufacturing and health care.")],
    [(WH, "You can't hate the work, because you can't rely on the big discoveries."),
     (SP, "as a student in high school, I didn't even know this profession existed.")],
    "Take the highest math class you can and one programming class. Physics leans on both.",
    ai=(SP, "We still cannot trust that what comes out of the AI machine will be 100% correct on the first try."), guests=(KU, GH, OS))
job("astronomer", "Astronomer", "science", "19-2011.00", "grad",
    "Astronomers study stars, planets, black holes and galaxies, mostly with computers and data from giant telescopes and detectors.",
    ["Analyze data from telescopes or detectors", "Simulate things too big or slow to watch", "Explain space to the public"],
    [("The route", "Most jobs need a PhD, usually in physics or astronomy.")],
    [(ZE, "I guess I would say that I'm a stellar paleontologist."),
     (OS, "I'm using supercomputers and all of the math I learned as a student to understand how the world works")],
    "Visit a planetarium or a local astronomy club night, and ask someone there how they got started.",
    ai=(ZE, "So learning how to code, and how to use these AI tools to help you code more efficiently, is going to be essential for people who want to go into the field moving forward."))

# ---------- Trades and hands-on work ----------
job("electrician", "Electrician", "trades", "47-2111.00", "none",
    "Electricians put in, test and repair the wiring that powers homes, hospitals, data centers and labs.",
    ["Read plans and run wire", "Test circuits and find faults", "Follow safety codes"],
    [("Apprenticeship", "Most electricians learn in a four- or five-year program that pays you while you train. Most states require a license."),
     ("Start as a helper", "Helpers usually need a high school diploma and learn on the job.")],
    [(GH, QUANTUM_TRADES)],
    "Search for electrician programs near you on Apprenticeship.gov and note what they ask for.")
job("plumber", "Plumber", "trades", "47-2152.00", "none",
    "Plumbers and pipefitters put in and repair the pipes that carry water, gas and steam.",
    ["Read plans and fit pipes", "Find and fix leaks", "Work in homes, factories and labs"],
    [("Apprenticeship", "Most learn in a four- to five-year program with paid work and classes. Plumbers generally need a license."),
     ("Start as a helper", "Helpers typically have a high school education and learn on the job.")],
    [(BH, "So I think nobody is really immune, except maybe plumbers and jobs like that.", "On which jobs AI might change least:"),
     (GH, QUANTUM_TRADES)],
    "Ask an adult to show you where the water shuts off at home, then trace where the pipes go.")
job("machinist", "Machinist", "trades", "51-4041.00", "none",
    "Machinists make precise metal parts, from car pistons to one-of-a-kind pieces for science experiments.",
    ["Set up machines from a computer design", "Cut metal to tiny measurements", "Measure and check every part"],
    [("Learn on the job", "You need a high school diploma. Machinists train at work, in an apprenticeship or at a technical college.")],
    [(KU, "There's a lot of art that goes into our work, which I honestly learned from very experienced machinists, about how to make something well.")],
    "See if your school, library or community college has a shop or makerspace, and make one part that has to fit another.")
job("farm-equipment-mechanic", "Farm equipment mechanic", "trades", "49-3041.00", "none",
    "These mechanics keep tractors and harvesters running. Today that means computers as well as engines.",
    ["Find out why a machine stopped", "Take it apart, fix it and test it", "Drive out to farms in busy seasons"],
    [("Learn on the job", "Most have a high school education and need three to four years to be fully trained."),
     ("Add a certificate", "Employers like them more and more. They usually take one to two years.")],
    [(SA, "The mechanic, to me, is a role model for understanding how technologies work, what they do, and how you can fix and repair them.")],
    "Fix one thing instead of replacing it: a bike, a lamp or a chair.")
job("farmer", "Farmer or rancher", "trades", "11-9013.00", "none",
    "Farmers and ranchers grow crops and raise animals, and run a business at the same time.",
    ["Plant, tend and harvest, or care for animals daily", "Repair and run machines", "Plan costs, sales and weather risks"],
    [("Learn by working", "Many grow up on a farm or start as farm workers."),
     ("Add school", "More farmers now take college classes in plants, animals, business or technology.")],
    [(SA, "you might own the vehicle, the big hunk of metal and rubber, but you're still licensing, still renting, the software.", "On farmers and the fight over who may repair a tractor:")],
    "Visit a farm or a farmers market and ask what technology changed the work most.", guests=(TO,),
    note="Pay goes up and down a lot from year to year.", edu="It varies")

# ---------- Arts and media ----------
job("cartoonist", "Cartoonist or illustrator", "arts", "27-1013.00", "none",
    "Cartoonists and illustrators tell stories and explain ideas in pictures.",
    ["Sketch ideas and redo them", "Work with writers and editors", "Find clients and sell your work"],
    [("Build a portfolio", "Artists don\u2019t all need formal training. What you can show matters most."),
     ("Art school", "Art school or college is a common way in, and a place to meet people.")],
    [(WH, "It also gives me a chance to work with incredibly talented artists, which elevates the books.", "Two of his physics books were made with cartoonists:")],
    "Explain one idea from science class in a four-panel comic.",
    note="The figures cover fine artists and illustrators. Many artists earn part of their living another way.")
job("musician", "Musician", "arts", "27-2042.00", "none",
    "Musicians play, write and record music. Many also teach or hold a second job.",
    ["Practice, a lot", "Play shows, sessions or lessons", "Handle bookings and money"],
    [("Teach yourself", "Many who play hip-hop, rock or folk are self-taught."),
     ("Formal training", "Classical and jazz players often study with a teacher or earn a music degree.")],
    [(SR, "I was a musician, very into the arts and music, and I think that gave me something of an activist consciousness")],
    "Play or sing for people once this month, even if it\u2019s five friends.", guests=(KL,),
    note="This pay is by the hour, because few musicians play full time all year.")
job("podcast-producer", "Podcast producer or host", "arts", "27-2012.00", "some",
    "Podcasters plan a show, find guests, record and edit. On small teams, one person does it all.",
    ["Research guests and write questions", "Record and edit sound", "Get the word out"],
    [("Just start", "You can make a show with a phone and free software. Ours began with two sisters."),
     ("Four-year route", "Jobs producing film, radio and TV usually ask for a bachelor\u2019s degree and experience.")],
    [(WH, "It's explaining, translating, choosing words, and coming up with analogies.", "On writing and podcasting:"),
     (SR, "That's a great way we're trying to reach people.", "On his podcast, Utopias:")],
    "Record a ten-minute interview with someone whose job you\u2019re curious about. Ask what surprised them most.",
    note="The figures cover producers and directors in film, TV, radio and theater. Many people make podcasts for the love of it, with little or no pay.")
job("writer", "Writer or author", "arts", "27-3043.00", "college",
    "Writers turn ideas into words people want to read, in books, articles, scripts, ads and manuals.",
    ["Research, draft and rewrite", "Pitch ideas to editors", "Make hard things easy to understand"],
    [("Write now", "School papers, blogs and small local jobs all build experience."),
     ("Four-year route", "Most writers have a bachelor\u2019s degree."),
     ("Alongside another job", "Several of our guests are scientists or professors who also write books.")],
    [(WH, "I wanted a book that was really accessible and understandable"),
     (AM, "learning to be a good writer", "On the most important part of her research training:")],
    "Rewrite one page of a textbook so that a sixth grader would enjoy it.", guests=(SA, TO, GH, RO, SR))

# ---------- Life, Decoded (2027 guests, recorded and coming soon: see SOON below) ----------
job("computational-biologist", "Computational biologist", "science", "19-1029.01", "grad",
    "Computational biologists use computers to study living things. They write programs that find patterns in DNA and other huge sets of data.",
    ["Write code that sorts and compares DNA", "Build a model, then test whether it gets real cells right", "Plan studies with scientists who run the lab experiments"],
    [("Start from either side", "Study biology and learn to code, or study computing and join a biology lab. Both lead here."),
     ("After college", "Most of these jobs ask for a master\u2019s degree or a PhD.")],
    [], "Look up one gene you\u2019ve heard of on MedlinePlus Genetics, a free government site. Write down what it does in one sentence a friend would understand.",
    note="The pay and outlook are for bioinformatics scientists, the closest job the Labor Department tracks. It counts them together with several other kinds of biologists.")
job("animal-behavior-scientist", "Animal behavior scientist", "science", "19-1023.00", "college",
    "Animal behavior scientists study what animals do and why: how they call, learn, feel and get along.",
    ["Watch or record animals and note exactly what they do", "Design fair tests, then study the results on a computer", "Share what you learn with farmers, zoos or people who protect wildlife"],
    [("Start with college", "Biology, zoology and psychology are all good places to begin. A four-year degree is enough for many first jobs."),
     ("To lead your own research", "That usually takes a PhD.")],
    [], "Watch one animal for ten minutes: a pet, a pigeon or a squirrel. Write down only what you see. Then write one question you could test.",
    note="The pay and outlook are for zoologists and wildlife biologists, the closest job the Labor Department tracks.")
job("synthetic-biologist", "Synthetic biologist", "science", "19-1021.00", "grad",
    "Synthetic biologists build with the parts of living things. They design new proteins, new abilities for cells and sometimes whole simple cells.",
    ["Design a change on a computer, then try it in the lab", "Run an experiment, see what failed and change one thing", "Follow safety rules and keep careful notes"],
    [("With a four-year degree", "Graduates in biology, chemistry or biochemistry can start by helping run experiments in a lab."),
     ("To lead a lab", "That usually takes a PhD and a few more years of training in someone else\u2019s lab.")],
    [], "Ask your chemistry or biology teacher how a cell makes a protein. Then draw it as a comic with four boxes.",
    note="The pay and outlook are for biochemists and biophysicists, the closest job the Labor Department tracks.")

# Extra words the search box should find, for topics that aren't in a job's own text
TAGS = {
    "astronomer": "space stars", "physicist": "space quantum particles math", "musician": "music band singing", "cartoonist": "art drawing comics",
    "podcast-producer": "audio radio sound", "farmer": "food animals outdoors", "farm-equipment-mechanic": "cars engines repair tractor", "rideshare-driver": "uber lyft car",
    "electrician": "construction building trade apprentice", "plumber": "construction building trade apprentice", "machinist": "metal manufacturing trade apprentice", "software-developer": "coding programming games apps",
    "computer-scientist": "coding programming ai machine learning", "information-security-analyst": "cybersecurity hacking privacy", "financial-analyst": "money investing stocks banking", "bank-loan-officer": "money banking",
    "economist": "money behavior", "clinical-psychologist": "mental health therapy therapist", "epidemiologist": "public health data", "emergency-physician": "doctor er hospital",
    "pediatrician": "doctor children kids", "registered-nurse": "nursing rn hospital", "high-school-teacher": "teaching education", "college-professor": "teaching research",
    "school-counselor": "education guidance", "lawyer": "attorney court law", "judge": "court law", "judicial-law-clerk": "court law", "policy-analyst": "government politics", "community-organizer": "activism government politics civil rights",
    "ai-auditor": "ethics fairness bias", "journalist": "news writing reporter", "writer": "books author", "research-assistant": "science data", "electrical-engineer": "engineering electronics", "chemical-engineer": "engineering chemistry",
    "biomedical-engineer": "engineering devices", "health-informatics-specialist": "data technology hospital", "chief-information-officer": "technology it", "ethnographer": "people culture anthropology", "management-consultant": "business",
    "computational-biologist": "bioinformatics genetics genome dna coding programming", "animal-behavior-scientist": "animals zoology zoologist wildlife ethology pets farm", "synthetic-biologist": "biochemist biochemistry chemistry cells genetics lab bioengineering",
    "project-manager": "business planning quantum", "hospital-manager": "business leadership", 
}

# ---------- checks and lookups ----------
BY = {c["slug"]: c for c in CAREERS}
FACTS_FILE = HERE / "career_facts.json"
FACTS = json.loads(FACTS_FILE.read_text(encoding="utf-8")) if FACTS_FILE.exists() else {"checked": "", "jobs": {}}
MNM = "https://www.mynextmove.org/profile/summary/"
ONETL = "https://www.onetonline.org/link/summary/"
FAMILY = {L, HO}

def flat(s):
    return s.replace("\u2019", "'").replace("\u2018", "'").replace("\u201c", '"').replace("\u201d", '"')

def curly(s):
    s = re.sub(r'(^|[\s(])"', "\\1\u201c", s).replace('"', "\u201d")
    return re.sub(r"(^|[\s(\u201c])'", "\\1\u2018", s).replace("'", "\u2019")

def when(slug, words):
    """Time of a quote. Stops the build if the guest didn't say exactly these words."""
    f = next((HERE / "transcripts").glob(f"q?-??-{slug}.txt"))
    at = who = None
    for line in f.read_text(encoding="utf-8").splitlines():
        m = re.match(r"([^:\[]{2,40}) \[(\d[\d:]*)\]: ", line)
        if m: who, at = m[1], m[2]
        if flat(words) in flat(line):
            if who in ("Acadia", "Alora"): sys.exit(f"careers.py: {who}, not the guest, said: {words[:60]}")
            return at
    sys.exit(f"careers.py: not word for word in {f.name}: {words[:80]}")

def quoted(c):
    q = [x[0] for x in c["quotes"]]
    if isinstance(c["ai"], tuple): q.append(c["ai"][0])
    return q

def guests_of(c):
    return list(dict.fromkeys(quoted(c) + list(c["more_guests"]) + [s for s in RELEASED if c["slug"] in ALSO.get(s, {})] + [g for g, _ in [SOON.get(c["slug"], ("", ""))] if is_out(g)]))

# The job each guest does now, listed first on the guest's page
OWN = {L: "hospital-manager", AM: "health-informatics-specialist", WA: "emergency-physician", PA: "chief-information-officer", HO: "epidemiologist", GO: "computer-scientist",
       WE: "lawyer", DU: "lawyer", GR: "lawyer", SR: "college-professor", OK: "lawyer", LE: "lawyer", BH: "economist", KL: "economist", RO: "ethnographer",
       SA: "college-professor", TO: "college-professor", DI: "college-professor", WH: "physicist", SP: "physicist", ZE: "astronomer", OS: "astronomer", KU: "physicist", GH: "physicist"}

def for_guest(slug, n=6):
    """Jobs to show on a guest's page: their own, then ones they talked about, then related ones."""
    said = [c["slug"] for c in CAREERS if slug in quoted(c)]
    rest = [c["slug"] for c in CAREERS if slug in c["more_guests"]]
    order = dict.fromkeys([OWN[slug]] + sorted(said, key=lambda s: BY[s]["school"] not in ("none", "some")) + rest)
    return [BY[s] for s in list(order)[:n]]

def href(c, up=""): return f"{up}careers/{c['slug']}.html"
def facts(c): return FACTS["jobs"].get(c["onet"]) if c["onet"] else None
def money(v): return v.replace(".00", "")
def hourly(f): return "." in f["pay"]

def guest_section(g):
    """The "Jobs like these" block on a guest page."""
    li = "".join(f'<li><a href="{href(c, "../")}">{e(c["name"])}</a> <span>{SCHOOL[c["school"]]}</span></li>' for c in ([BY[s] for s in g["jobs"]] if g.get("jobs") else for_guest(g["slug"])))
    m = connect.for_guest(g["slug"])
    maj = f'<h3 class="mj-h">Majors that fit this episode</h3>{connect.chips(m, "../")}' if m else ""
    return f'''<section class="band alt" aria-labelledby="jobs"><div class="wrap">
  <h2 id="jobs">Jobs from this conversation</h2>
  <p>Work {e(g["short"])} does, has done or talked about.</p>
  <ul class="job-links">{li}</ul>{maj}
  <div class="btns"><a class="btn" href="../careers.html">All {len(CAREERS)} jobs</a><a class="btn" href="../majors.html">All 100 majors</a></div>
</div></section>'''

# ---------- how each job connects to the show (careers.html) ----------
# series number -> job slug -> (guest, line). [Name] in the line links to that guest's page. Order is the order on the page:
# work our guests do or have done comes first. Every line must be true to the transcript or the guest's introduction.
SHOWN = {
    1: {
        "emergency-physician": (WA, "[Dr. Gabriel Wardi] does this job."),
        "pediatrician": (PA, "[Dr. Natalie Pageler] is a pediatrician who cares for very sick children."),
        "hospital-manager": (L, "[Dr. Christopher Longhurst]* runs a children\u2019s hospital."),
        "chief-information-officer": (PA, "[Dr. Natalie Pageler] does this job now."),
        "health-informatics-specialist": (AM, "[Dr. Julia Adler-Milstein] leads this kind of work at UCSF."),
        "epidemiologist": (HO, "[Dr. Erin Holve]* calls it \u201cthe science of public health.\u201d"),
        "computer-scientist": (GO, "[Dr. Mayank Goel] builds health tools that run on phones and watches."),
        "biomedical-engineer": (WA, "[Dr. Gabriel Wardi] studied this before medical school."),
        "management-consultant": (AM, "[Dr. Julia Adler-Milstein] started her career in this job."),
        "research-assistant": (AM, "[Dr. Julia Adler-Milstein] found out she loved research in this job."),
        "registered-nurse": (L, "[Dr. Christopher Longhurst]* wants AI to give nurses more time with patients."),
        "medical-scribe": (WA, "[Dr. Gabriel Wardi] talks about how AI is changing this job."),
    },
    2: {
        "lawyer": (WE, "[Nathan Wessler] does this job. He argued a privacy case at the Supreme Court."),
        "judicial-law-clerk": (WE, "[Nathan Wessler] did this for a year after law school."),
        "community-organizer": (WE, "[Nathan Wessler] did this before law school."),
        "judge": (GR, "[Dr. Maura Grossman] says she\u2019d choose this if she started over."),
        "clinical-psychologist": (GR, "[Dr. Maura Grossman] did this for close to a decade before law school."),
        "school-counselor": (LE, "[Jennifer Leonard] was a career counselor for law students."),
        "musician": (SR, "[Dr. Ramesh Srinivasan] played in bands in college. He says it shaped how he sees the world."),
        "policy-analyst": (OK, "[Clarence Okoh] explains why AI needs people who can write better rules."),
        "ai-auditor": (LE, "[Jennifer Leonard] expects this to be one of the new jobs AI creates."),
        "information-security-analyst": (WE, "[Nathan Wessler] talks about the people who keep our messages private."),
    },
    3: {
        "economist": (BH, "[Dr. Syon Bhanot] does this job. So does Aaron Klein."),
        "ethnographer": (RO, "[Dr. Alex Rosenblat] does this job. She rode along with gig drivers in 25 cities."),
        "journalist": (RO, "[Dr. Alex Rosenblat] now works in a newsroom."),
        "financial-analyst": (DI, "[Dr. Berkeley Dietvorst] planned on a job in finance, then got curious about how people predict."),
        "chemical-engineer": (SA, "[Dr. Jathan Sadowski] was studying for this until one philosophy class."),
        "rideshare-driver": (RO, "[Dr. Alex Rosenblat] wrote a book about drivers managed by an app."),
        "bank-loan-officer": (KL, "[Aaron Klein] explains how loans went from a banker\u2019s opinion to a computer score."),
        "farm-equipment-mechanic": (SA, "[Dr. Jathan Sadowski] calls the mechanic \u201ca role model.\u201d"),
        "farmer": (SA, "[Dr. Jathan Sadowski] explains why farmers are fighting to fix their own tractors."),
    },
    4: {
        "physicist": (WH, "[Dr. Daniel Whiteson] does this job. So do most of the guests in this series."),
        "astronomer": (ZE, "[Dr. Michael Zevin] does this job, at a planetarium."),
        "college-professor": (GH, "[Dr. Shohini Ghose] does this job. So do more than half of our guests."),
        "writer": (WH, "[Dr. Daniel Whiteson] writes books about space and physics."),
        "podcast-producer": (WH, "[Dr. Daniel Whiteson] does this too. So do we."),
        "cartoonist": (WH, "[Dr. Daniel Whiteson] makes his books with cartoonists."),
        "high-school-teacher": (SP, "[Dr. Artemis Spyrou] planned to do this when she started college."),
        "electrical-engineer": (OS, "[Dr. Brian O\u2019Shea] started college in this."),
        "software-developer": (OS, "[Dr. Brian O\u2019Shea] says learning to program is how you understand computers."),
        "machinist": (KU, "[Dr. Noah Kurinsky] learned from machinists how to build things well."),
        "electrician": (GH, "[Dr. Shohini Ghose] says quantum computers need this work."),
        "plumber": (GH, "[Dr. Shohini Ghose] says quantum computers need this work too."),
        "project-manager": (GH, "[Dr. Shohini Ghose] says the quantum industry needs this skill."),
    },
}
# 2027 guests, by the jobs they do, have done or really talk about: guest -> job slug -> line. Each line is added under the job's
# first one once the guest's episode is out. Their own new job, if it has one, goes in SOON instead. Add quotes to the job itself when the transcript is on the site.
ALSO = {
    "maxwell-libbrecht": {
        "computer-scientist": "[Dr. Maxwell Libbrecht] does this job too. He uses AI to map our DNA.",
        "college-professor": "[Dr. Maxwell Libbrecht] does it too, and spends most of his time on research.",
        "software-developer": "[Dr. Maxwell Libbrecht] did this job before his PhD.",
    },
}
RELEASED = [g["slug"] for g in released_next_guests()]
_miss = [s for s in RELEASED if s not in ALSO] + [j for jobs in ALSO.values() for j in jobs if j not in BY]
if _miss: sys.exit(f"careers.py: fix ALSO: {', '.join(_miss)}")
# Jobs a guest only named in passing, taken out Jan 1, 2027 (Acadia). Their old addresses lead to careers.html.
LEFT_OUT = ("respiratory-therapist", "medical-receptionist", "nurse-practitioner", "physician-assistant", "veterinarian", "biostatistician", "chef")
# Jobs from guests we have recorded whose episodes aren't out yet: job slug -> (guest, line). Same rules as SHOWN. Until the
# episode is out the page shows the name and "Episode coming soon", with no link and no quotes (Acadia, Jan 2, 2027).
# Once the episode has links in site_data.py and guests/<slug>.html exists, the name turns into a link by itself (build twice).
SOON = {
    "computational-biologist": ("maxwell-libbrecht", "[Dr. Maxwell Libbrecht] does this job."),
    "animal-behavior-scientist": ("elodie-mandel-briefer", "[Dr. Elodie Mandel-Briefer] does this job."),
    "synthetic-biologist": ("kate-adamala", "[Dr. Kate Adamala] does this job."),
}
_NEXT_EP = {x["guest"].split(",")[0].lower().replace(" ", "-"): x for x in NEXT["episodes"]}
def is_out(slug): return bool(slug) and bool(_NEXT_EP[slug]["links"]) and (HERE.parents[1] / "guests" / f"{slug}.html").exists()
_bad = [g for g, _ in SOON.values() if g not in _NEXT_EP]
if _bad: sys.exit(f"careers.py: SOON names a guest who is not in site_data.py: {_bad}")
_placed = [s for jobs in SHOWN.values() for s in jobs] + list(SOON)
if sorted(_placed) != sorted(BY): sys.exit("careers.py: every job must be in SHOWN or SOON exactly once")
SERIES_OF = {s: q for q, jobs in SHOWN.items() for s in jobs}
NEXT_PAGE = f"series/{NEXT_YEAR}-q{NEXT['q']}.html"
def series_title(slug): return SERIES[SERIES_OF[slug]]["title"] if slug in SERIES_OF else NEXT["title"]

def soon_line(slug):
    """Plain words for a guest whose episode isn't out yet."""
    return e(SOON[slug][1].replace("[", "").replace("]", "")) + " <b>Episode coming soon.</b>"

def link_line(slug, line):
    """The line under a job's name that says which guest it came from."""
    a, rest = line.split("]", 1)
    fam = ""
    if rest.startswith("*"): fam, rest = '<a class="fn" href="#family-note" aria-label="Family member, see note below">*</a>', rest[1:]
    if (slug in FAMILY) != bool(fam): sys.exit(f"careers.py: family asterisk missing or not needed: {line}")
    return f'<p class="job-from"><a href="guests/{slug}.html">{e(a[1:])}</a>{fam}{e(rest)}</p>'

# ---------- pages ----------
def schooling(c):
    f = facts(c)
    s = c["edu"] or (f and f["school"]) or ""
    s = s.replace("associate's degree or other 2-year degree", "two-year degree").replace("'", "\u2019")
    return s[:1].upper() + s[1:]

def quote_html(q, gs, up):
    slug, words, *lead = q
    g = gs[slug]; when(slug, words); url, at = link(slug, words)
    # an excerpt that starts or stops mid-sentence says so
    w = curly(words)
    w = ("" if w[0].isupper() else "\u2026") + w + ("" if re.search(r"[.?!][\u201d]?$", w) else "\u2026")
    star = '<a class="fn" href="#family-note" aria-label="Family member, see note below">*</a>' if slug in FAMILY else ""
    return f'''{f"<p class='c-lead'>{e(lead[0])}</p>" if lead else ""}<figure class="c-quote"><blockquote><p>\u201c{e(w)}\u201d</p></blockquote>
<figcaption><a href="{up}guests/{slug}.html">{e(g["name"])}</a>{star}, {e(g["role_short"])} <span><a href="{url}">Watch this moment<span class="sr-only"> with {e(g["name"])} on YouTube, at</span> ({at})</a> \u00b7 <a href="{up}transcripts/{slug}.html">Transcript</a></span></figcaption></figure>'''

GROWTH = {"Much faster than average (7% or higher)": "Growing much faster than most jobs", "Faster than average (5% to 6%)": "Growing faster than most jobs",
          "Average (3% to 4%)": "Growing about as fast as most jobs", "Slower than average (1% to 2%)": "Growing slowly",
          "Little or no change": "Staying about the same", "Decline (-1% or lower)": "Shrinking"}

def pay_block(c):
    f = facts(c)
    if not f:
        return f'''<div class="c-fact"><dt>Typical pay</dt><dd>No official figure yet</dd></div><div class="c-fact"><dt>Usual schooling</dt><dd>{e(schooling(c))}</dd></div>'''
    per = "an hour" if hourly(f) else "a year"
    growth = GROWTH[f["growth"]]
    return f'''<div class="c-fact"><dt>Typical pay</dt><dd><strong>{money(f["pay"])} {per}</strong> Half earn more and half earn less. One in ten earns {money(f["low"])} or less, and one in ten earns {money(f["high"])} or more.</dd></div>
<div class="c-fact"><dt>Usual schooling</dt><dd>{e(schooling(c))}</dd></div>
<div class="c-fact"><dt>Outlook, {f["years"].replace("-", " to ")}</dt><dd><strong>{growth}</strong> About {f["openings"]} openings a year across the country, counting people who leave or retire.</dd></div>'''

def game(c):
    """The small game under "What you might do". Hidden until js/job-games.js has drawn it."""
    kind, q, data = GAMES[c["slug"]]
    n = game_note("job", c["slug"]); blob = json.dumps({"kind": kind, "data": data}, ensure_ascii=False).replace("</", "<\\/")
    return f'''<div class="jg" id="job-game" data-field="{c["field"]}" role="group" aria-labelledby="jg-h" hidden>
    <h2 id="jg-h">Try the job</h2><p class="jg-q">{e(q)}</p><p class="jg-how">{e(n["how"])}</p><div class="jg-area"></div><p class="jg-out" role="status"></p><p class="jg-why"><b>On the job</b> <span>{e(n["why"])}</span></p>
    <script type="application/json" id="job-game-data">{blob}</script></div>'''

def started_block(slug, up):
    """"Where our guests started": the first majors and turns of guests who do this job or have done it (started.py)"""
    star = lambda g: '<a class="fn" href="#family-note" aria-label="Family member, see note below">*</a>' if g in FAMILY else ""
    li = "".join(f'<li><h4><a href="{up}guests/{g}.html">{e(s["name"])}</a>{star(g)}</h4><p>{e(s["path"])} Now: {e(s["now"])}.</p></li>' for g, s in started.for_job(slug))
    return f'<div class="c-screen"><h3 class="mj-h">Where our guests started</h3><ul class="c-paths c-start">{li}</ul></div>' if li else ""

def read_ai():
    """job_ai.txt: three guesses per job about what AI is changing. Stops the build if a job is missing or a line is incomplete."""
    out, slug = {}, None
    for n, line in enumerate((HERE / "job_ai.txt").read_text(encoding="utf-8").splitlines(), 1):
        line = line.strip()
        if not line or line.startswith("#"): continue
        if line.startswith("@"): slug = line[1:]; out[slug] = []; continue
        p = [x.strip() for x in line.split("|")]
        if len(p) not in (8, 9) or not all(p) or not p[7].startswith("https://") or len({*p[2:5]}) != 3 or (len(p) == 9 and p[8] != "early"): sys.exit(f"job_ai.txt: check line {n}")
        out[slug].append(p)
    bad = sorted(set(out) ^ set(BY)) + [s for s, x in out.items() if len(x) != 3]
    if bad: sys.exit(f"job_ai.txt: every job needs three guesses, check {bad}")
    return out
AI = read_ai()
AI_CHECKED = "2027-01-02"  # move this after each monthly check of job_ai.txt

def read_similar():
    """job_similar.txt: three jobs with something in common, for each job page."""
    out, slug = {}, None
    for n, line in enumerate((HERE / "job_similar.txt").read_text(encoding="utf-8").splitlines(), 1):
        line = line.strip()
        if not line or line.startswith("#"): continue
        if line.startswith("@"): slug = line[1:]; out[slug] = []; continue
        k, why = (x.strip() for x in line.split("|"))
        if k not in BY or k == slug or not why: sys.exit(f"job_similar.txt: check line {n}")
        out[slug].append((k, why))
    bad = sorted(set(out) ^ set(BY)) + [s for s, x in out.items() if len({k for k, _ in x}) != 3]
    if bad: sys.exit(f"job_similar.txt: every job needs three different jobs, check {bad}")
    return out
SIMILAR = read_similar()

def ai_block(slug):
    """Three guesses. Without the script (and on paper) they read as three short facts with their sources."""
    return guess_block(AI[slug], "Guess first, then see what really happened.", nice(AI_CHECKED))

def guess_block(rows, how, checked):
    """Rows like read_ai() gives: topic, question, right, other, other, what happened, source, link (source can be empty), maybe "early". js/careers.js plays it."""
    li = ""
    for i, row in enumerate(rows):
        topic, q, *opts, text, src, url = row[:8]
        early = "<br/>Other scientists hadn\u2019t reviewed this study yet when we read it." if len(row) == 9 else ""
        mixed = sorted(opts, key=lambda o: hashlib.md5((q + o).encode()).hexdigest())
        b = "".join(f'<button type="button" class="jg-b"{" data-ok" if o == opts[0] else ""}>{e(o)}</button>' for o in mixed)
        src = f'<p class="ai-src">Source: <a href="{e(url)}">{e(src)}</a>{early}</p>' if src else ""
        li += f'''<li><h3 id="ai-{i}">{e(topic)}</h3><p class="ai-q">{e(q)}</p><div class="ai-o" role="group" aria-labelledby="ai-{i}" hidden>{b}</div>
<div class="ai-a" aria-live="polite"><div><p><strong>{e(opts[0])}.</strong> {e(text)}</p>{src}</div></div></li>'''
    fine = f'<p class="fine">AI keeps changing, so we look for newer studies all year. Last checked {checked}.</p>' if checked else ""
    return f'''<p class="ai-how" hidden>{how}</p><ul class="jg ai-g">{li}</ul><div class="btns ai-all" hidden><button class="btn" type="button">Show all answers</button></div>{fine}'''

WAYS_LINE = '<p class="c-screen c-ways">How <a href="../other-ways.html">apprenticeships, community college and certificates</a> work, and <a href="../paying.html">how to pay for them</a>.</p>'

def career_body(c, gs, qr):
    up = "../"; f = facts(c)
    field = series_title(c["slug"])
    day = "".join(f"<li>{e(d)}</li>" for d in c["day"])
    paths = "".join(f"<li><h3>{e(a)}</h3><p>{e(b)}</p></li>" for a, b in c["paths"])
    quotes = "".join(quote_html(x, gs, up) for x in c["quotes"])
    who = f'''<section aria-labelledby="heard"><div class="wrap">
  <h2 id="heard">What we heard on the show</h2>{quotes}
  <p class="fine">Quotes are lightly edited for length and clarity.</p>
</div></section>''' if quotes else ""
    more = ""
    if c["ai"]:
        more = '<h3 class="mj-h">From the show</h3>' + (quote_html(c["ai"], gs, up) if isinstance(c["ai"], tuple) else f'<p>{e(c["ai"])}</p>')
    ai = f'''<section aria-labelledby="ai"><div class="wrap">
  <h2 id="ai">What AI is changing</h2>{ai_block(c["slug"])}{more}
</div></section>'''
    app = '<li><a href="https://www.apprenticeship.gov/apprenticeship-job-finder">Find paid apprenticeships</a> <span>Apprenticeship.gov, U.S. Department of Labor</span></li>' if c["field"] == "trades" and c["slug"] in ("electrician", "plumber", "machinist", "farm-equipment-mechanic", "chef") else ""
    src = f'''<li><a href="{MNM}{c["onet"]}">{e(f["title"])} on My Next Move</a> <span>pay in your state, skills and more</span></li>
<li><a href="{ONETL}{c["onet"]}">{e(f["title"])} on O*NET OnLine</a> <span>the full details</span></li>''' if f else '<li><a href="https://www.mynextmove.org/">Search My Next Move</a> <span>the U.S. Department of Labor\u2019s free career site for students</span></li>'
    heard = [gs[s] for s in guests_of(c)]
    listen = '<ul class="btns c-plain">' + "".join(f'<li><a class="btn" href="{up}guests/{g["slug"]}.html">{e(g["name"])}</a></li>' for g in heard) + "</ul>" if heard else f'<p>{soon_line(c["slug"])} <a href="{up}{NEXT_PAGE}">See who\u2019s in {e(NEXT["title"])}</a></p>'
    fam = '<p class="note" id="family-note"><span aria-hidden="true">* </span>Erin Holve and Christopher Longhurst are our aunt and uncle. Every other guest came through outreach.</p>' if FAMILY & set(quoted(c) + [g for g, _ in started.for_job(c["slug"])]) else ""
    rel = "".join(f'<li><a href="{k}.html">{e(BY[k]["name"])}</a> <span>{e(why)}</span><span class="c-sch">{SCHOOL[BY[k]["school"]]}</span></li>' for k, why in SIMILAR[c["slug"]])
    note = f'<p class="fine">{e(c["note"])}</p>' if c["note"] else ""
    stamp = f'<p class="fine">Pay is for {f["pay_year"]}, United States. Source: U.S. Bureau of Labor Statistics, shown on O*NET OnLine and My Next Move by the U.S. Department of Labor, Employment and Training Administration (<a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>). We shortened the wording. Checked {nice(FACTS["checked"])}.</p>' if f else ""
    m = connect.for_job(c["slug"])
    maj = f'<h3 class="mj-h">{"Majors, if you go to college" if c["school"] in ("none", "some") else "Majors that can lead here"}</h3>{connect.chips(m, up)}{connect.plan_for_job(c["slug"], up)}' if m else ""
    return f'''<main id="main" class="career">
<div class="hero"><div class="wrap">
  <p class="eyebrow"><a href="../careers.html" style="color:inherit">Career library</a> \u00b7 {e(field)}</p>
  <h1>{e(c["name"])}</h1>
  <p class="lede">{e(c["what"])}</p>
  <p class="c-school"><span class="tag">{SCHOOL[c["school"]]}</span></p>
</div></div>
<section aria-labelledby="like"><div class="wrap c-two">
  <div><h2 id="like">What you might do</h2><ul class="c-day">{day}</ul>{game(c)}</div>
  <div><h2>The facts</h2><dl class="c-facts">{pay_block(c)}</dl>{note}{stamp}</div>
</div></section>
<section class="band alt" aria-labelledby="in"><div class="wrap">
  <h2 id="in">Ways in</h2><ul class="c-paths">{paths}</ul>{WAYS_LINE if c["school"] in ("none", "some") else ""}{started_block(c["slug"], up)}{maj}
</div></section>
{who}{ai}
<section aria-labelledby="try"><div class="wrap">
  <div class="pf-try c-try"><h2 id="try" class="pf-lbl">Try this</h2><p>{e(c["try_"])}</p></div>
  <h2 class="c-gap">Look it up</h2><ul class="job-links c-src">{app}{src}</ul>
</div></section>
<div class="wrap c-print"><div class="c-qr" aria-hidden="true">{qr}</div><p>Paths of Curiosity in an AI World, a free podcast about careers and AI.<br/>pathsofcuriosity.com/{href(c)}</p></div>
<section class="band alt c-screen" aria-labelledby="listen"><div class="wrap">
  <h2 id="listen">Guests to hear next</h2>{listen}
  <h2 class="c-gap">Jobs with something in common</h2><ul class="job-links c-sim">{rel}</ul>
  <div class="btns"><a class="btn" href="../compare-jobs.html#{c["slug"]}+{SIMILAR[c["slug"]][0][0]}">Compare it with another job</a><a class="btn" href="../my-plan.html#{c["slug"]}">Put it on my plan</a><a class="btn gold" href="../careers.html">All {len(CAREERS)} jobs</a><button class="btn" type="button" data-print>Print this page</button></div>{fam}
</div></section>
</main>'''

def nice(iso):
    import datetime
    d = datetime.date.fromisoformat(iso); return f"{d:%B} {d.day}, {d.year}"

def blurb(c):
    first = c["what"].split(". ")[0].rstrip(".") + "."
    return first if len(first) > 60 else c["what"]

def star(what):
    """Asterisk that leads to the note at the bottom of the library."""
    return f'<a class="fn" href="#pay-note" aria-label="Note about {e(what)}">*</a>'

def library_body(gs):
    year = max(f["pay_year"] for f in FACTS["jobs"].values())
    n = sum(c["school"] == "none" for c in CAREERS)
    groups = ""
    shelves = [(q, SERIES[q]["title"], f'Jobs from our {["health", "law", "behavior", "science"][q - 1]} series. <a href="series/2026-q{q}.html">Meet the six guests</a>', jobs) for q, jobs in SHOWN.items()]
    shelves.append((NEXT["key"], NEXT["title"], f'Jobs from our new {NEXT_YEAR} series. <a href="{NEXT_PAGE}">Meet the guests</a>', SOON))
    for q, title, about, jobs in shelves:
        cards = ""
        for slug, (guest, line) in jobs.items():
            c = BY[slug]; f = facts(c)
            pay = f'Typical pay: {money(f["pay"])} {"an hour" if hourly(f) else "a year"}{star("pay for " + c["name"])}' if f else "No official pay figure yet"
            names = " ".join(gs[s]["name"] for s in guests_of(c)) or line.split("]")[0]
            came = link_line(guest, line) if slug in SERIES_OF or is_out(guest) else f'<p class="job-from">{soon_line(slug)}</p>'
            cards += f'''<li class="job" data-school="{c["school"]}" data-find="{e((c["name"] + " " + title + " " + FIELDS[c["field"]][0] + " " + c["what"] + " " + " ".join(c["day"]) + " " + TAGS.get(c["slug"], "") + " " + names).lower())}"><h3><a href="{href(c)}">{e(c["name"])}</a></h3>{came}{"".join(link_line(s, ALSO[s][slug]) for s in RELEASED if slug in ALSO[s])}<p>{e(blurb(c))}</p><p class="job-pay">{pay}</p><p class="job-school">{SCHOOL[c["school"]]}{star("schooling for " + c["name"]) if c["school"] == "none" else ""}</p></li>'''
        groups += f'''<section class="job-group" aria-labelledby="s-{q}"><h2 id="s-{q}">{e(title)}</h2><p class="job-series">{about}</p><ul class="jobs">{cards}</ul></section>'''
    btn = '<button class="btn" type="button" data-school="all" aria-pressed="true">All jobs</button>' + "".join(
        f'<button class="btn" type="button" data-school="{k}" aria-pressed="false">{v}</button>' for k, v in SCHOOL.items())
    return f'''<main id="main">
<div class="hero"><div class="wrap">
  <p class="eyebrow">For students, families and counselors</p>
  <h1>Career library</h1>
  <p class="lede">There are thousands of jobs out there. These {len(CAREERS)} came up in our interviews, and each one shows what AI is changing and who to listen to. You can start {n} without a four-year degree. Stuck between two? <a href="compare-jobs.html">Compare them</a>.</p>
  <div class="btns"><a class="btn" href="career-quiz.html">Not sure? Take the career quiz</a><a class="btn" href="majors.html">Thinking about college majors?</a></div>
</div></div>
<div class="wrap job-lib">
  <div class="job-tools" id="no-degree" role="search" aria-label="Find a job">
    <label for="job-search">Search by job, topic or guest</label>
    <input id="job-search" type="search" autocomplete="off" placeholder="Try nurse, space or music">
    <div class="job-filters" role="group" aria-label="How much school">{btn}</div>
    <p class="fine" id="job-status" role="status"></p>
  </div>
  {said("clarence-okoh", "a lot of the jobs I\u2019ve done didn\u2019t actually exist when I was a kid.", "[Clarence Okoh], civil rights lawyer")}
  {groups}
  <p class="note" id="family-note" tabindex="-1"><span aria-hidden="true">* </span>Erin Holve and Christopher Longhurst are our aunt and uncle. Every other guest came through outreach.</p>
  <p class="note" id="pay-note" tabindex="-1"><span aria-hidden="true">* </span>Pay is the {year} U.S. midpoint, and pay, schooling and outlook come from the Department of Labor (<a href="https://www.mynextmove.org/">My Next Move</a> and <a href="https://www.onetonline.org/">O*NET OnLine</a>, <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>, wording shortened). Pay where you live may differ, so check your own state. \u201cNo four-year degree needed\u201d jobs may still take training, a license or a two-year degree. Quotes are from our interviews. <a href="index.html?page=careers.html#mistake">Spot a mistake? Tell us.</a></p>
</div>
</main>'''
