"""Words for Career Day in a Box. build.py turns them into the files in teach/career-day/.
Clip times are seconds of the YouTube video, cut shorter than the clip guide's so three tables fit in one class period.
Each clip starts at a question from Acadia and stops just before the next one (times from the transcripts)."""

# The clip everyone watches together. It stops before 12:45, where a claim starts that we don't repeat (see the interview fact-check).
TOGETHER = dict(slug="jennifer-leonard", start=498, stop=764, title="Weeks of work, done in minutes",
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
    jobs=["registered-nurse", "respiratory-therapist", "medical-receptionist", "pediatrician", "biomedical-engineer", "health-informatics-specialist"]),
 dict(n=2, name="Law and public life", slug="clarence-okoh", start=1149, stop=1348, title="Will a person ever read your application?",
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
    path=["Loved dinosaurs as a kid", "Studied astronomy and physics, with a minor in music", "Took time off to play music and teach at a planetarium", "Went back for a PhD. Now an astronomer at that same planetarium"],
    jobs=["project-manager", "software-developer", "information-security-analyst", "electrical-engineer", "computer-scientist", "astronomer"]),
 dict(n=5, name="Hands-on and creative work", slug=None, title="Which parts of a job can AI do?",
    about="You don\u2019t need a four-year degree for any of these. Pick one and look it up, or use this sign.",
    work={"electrician": "Puts in, tests and repairs wiring", "plumber": "Puts in and repairs pipes for water, gas and steam", "machinist": "Makes precise metal parts, from car pistons to science gear",
          "chef": "Leads a kitchen: the menu, the food orders and the team", "cartoonist": "Tells stories and explains ideas in pictures"},
    ask="Which parts of this job could AI help with? Which parts still need a person?",
    jobs=["electrician", "plumber", "machinist", "chef", "cartoonist"]),
]

PLAN = [(5, "Start", "Students write their first answer (page 1 of the passport)."),
        (9, "Watch together", "Play one clip for everyone, then talk in pairs."),
        (24, "Three tables", "Groups visit three of the five tables, 8 minutes each."),
        (7, "Next step", "Students answer the first question again and pick a next step.")]
ROUND = ["Play the clip on the sign (2 to 4 minutes).", "Talk about the question together.", "Fill in one stop in your passport."]
OPENING = "Name a job you\u2019d like to know more about. Why that one?"
NEXT = [("One job to look up", "Find it in the career library."), ("One person to ask", "Who does this job, or knows someone who does?"), ("One thing to try", "A class, a club, a book or a visit.")]
FACTS = "Training and pay for 51 jobs: pathsofcuriosity.com/careers"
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
