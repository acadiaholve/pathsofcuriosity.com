"""The semester course page (course.html). The plan is in tools/teach/course/plan.py and the handouts are built by build.py there."""
import html, pathlib, sys
import lessons
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "teach" / "course"))
import plan
e = html.escape
FILES = [("Course_Guide", "Course guide", "For the teacher: every week and class, scoring guides, a plan for homeschool families and standards."),
         ("Student_Pack", "Student pack", "For students: the four projects, a career notebook and the steps for interviewing someone."),
         ("Syllabus", "Syllabus", "Two pages to change and send home. Use the Word file.")]

def body(series, gs, q_icon, guest_href):
    by = {g["slug"]: g for g in gs}
    def cell(c):
        k, x = c
        if k == "lesson":
            g = by[x]; star = '<a class="fn" href="#family-note" aria-label="Family member, see note below">*</a>' if g["family"] else ""
            return f'<a href="lessons.html#{x}">{e(lessons.text(lessons.LESSONS[x]["title"]))}</a> with {e(g["name"])}{star}'
        if k == "kit": return f'Activity kit: <a href="teach-this.html#kits">{e(plan.KITS[x][0])}</a>'
        if k == "careers": return f'Careers class: {e(lessons.text(plan.CAREERS[x][0]))}'
        if k == "plan": return f'Start the project: {e(plan.PROJECTS[x]["name"])}'
        return {"make": "Make the project", "share": "Share the project", "check": "Unit check"}[k]
    units = ""
    for i, u in enumerate(plan.UNITS):
        weeks = [(w, W) for w, W in enumerate(plan.WEEKS, 1) if W["unit"] == u]
        rows = "".join(f'<dt>Week {w}</dt><dd><ul>{"".join(f"<li>{cell(c)}</li>" for c in W["classes"])}</ul></dd>' for w, W in weeks)
        P = plan.PROJECTS[u]
        units += f'''<section{' class="band alt"' if i % 2 == 0 else ""} aria-labelledby="unit{u}"><div class="wrap">
  <h2 id="unit{u}" class="clip-h"><span class="q-tile sm" aria-hidden="true">{q_icon(u, 22)}</span>Unit {u}: {e(series[u]["title"])}</h2>
  <p>{e(lessons.text(plan.UNITS[u]["ask"]))}</p>
  <dl class="know-list course-weeks">{rows}</dl>
  <p class="alt-plan"><strong>The project: {e(P["name"] if P["name"][-1] in "?!" else P["name"] + ".")}</strong> {e(lessons.text(P["one"]))}</p>
</div></section>
'''
    files = ""
    for f, name, what in FILES:
        files += f'<div><h3>{name}</h3><p>{e(what)}</p><p><a href="teach/course/{f}.pdf" data-track="{name}|view"><span class="sr-only">{name} </span>PDF</a> \u00b7 <a href="teach/course/{f}.docx" download data-track="{name}|download"><span class="sr-only">{name} </span>Word</a></p></div>'
    grades = "".join(f"<dt>{p}%</dt><dd>{e(a)}</dd>" for a, p, _ in plan.GRADES)
    return f'''<main id="main">
<div class="hero"><div class="wrap">
  <p class="eyebrow">For teachers and homeschool families</p>
  <h1>{e(plan.TITLE)}</h1>
  <p class="lede">A free semester course for grades 9 to 12. Students hear from 24 people about how AI is changing their work, then interview someone themselves.</p>
  <nav class="qnav" aria-label="On this page"><a class="btn" href="#files">Get the files</a><a class="btn" href="#fit">Fit your schedule</a><a class="btn" href="#unit1">The four units</a><a class="btn" href="#home">At home</a></nav>
</div></div>
<section aria-labelledby="files"><div class="wrap">
  <h2 id="files">Three files to run it</h2>
  <p>The lessons and kits are already on this site. These files put them in order and add everything between them.</p>
  <div class="ways">{files}</div>
  <p class="alt-plan"><strong>This is new.</strong> No class has tried it yet, so the timings and scoring are our best guess. If you teach any of it, <a href="feedback.html">tell us how it went</a>.</p>
</div></section>
<section class="band alt" aria-labelledby="fit"><div class="wrap">
  <h2 id="fit">Fit your schedule</h2>
  <p>The plan is 18 weeks with three classes a week, each 50 or 45 minutes.</p>
  <dl class="know-list by-time">
    <dt>Five classes a week</dt><dd>The guide has two extra days for every week.</dd>
    <dt>90-minute blocks</dt><dd>Teach two classes in each block.</dd>
    <dt>Nine weeks</dt><dd>Teach week 1 and any two units.</dd>
  </dl>
</div></section>
<section aria-labelledby="w1"><div class="wrap">
  <h2 id="w1">Week 1: listen, ask and make a case</h2>
  <p>Students look into a job, learn to listen like an interviewer and write their first argument. The guide has a plan for all three classes.</p>
</div></section>
{units}<section class="band alt" aria-labelledby="ep"><div class="wrap">
  <h2 id="ep">Week 18: Your Episode</h2>
  <p>Over the semester, each student interviews an adult their family or school already knows. They tell that person\u2019s story as a recording, a piece of writing or a poster, and share it with the class. Students with no one to interview can use our interviews.</p>
  <h3 class="know">How it\u2019s graded</h3>
  <dl class="know-list by-time">{grades}</dl>
</div></section>
<section aria-labelledby="home"><div class="wrap">
  <h2 id="home">Teaching it at home</h2>
  <p>The course works with one student. The guide shows a week at home, which lessons need a small change and how to use a group activity with one or two people. Your school or state decides what counts for credit, and the guide lists the hours.</p>
  <p class="alt-plan"><strong>Before you start:</strong> some interviews cover heavier subjects or share strong opinions. See <a href="families.html#before">what to know before you listen</a>.</p>
  <p class="note" id="family-note"><span aria-hidden="true">* </span>{e(series[1]["family"])}</p>
  <div class="btns"><a class="btn" href="lessons.html">All 24 lessons</a><a class="btn" href="teach-this.html">Back to Teach This</a></div>
</div></section>
</main>'''
