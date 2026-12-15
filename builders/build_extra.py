import os, sys
sys.path.insert(0, os.path.dirname(__file__))
import shared as S
from elementor_lib import section, shortcode_widget, section_of
CALL='<a class="ise-btn ise-btn--ghost ise-btn--on-dark" href="https://outlook.office365.com/owa/calendar/ISERPCallBookingPage@ulcampus.onmicrosoft.com/bookings/" target="_blank" rel="noopener">Book a call</a>'
def sec(inner, klass=""): return section(S.band(inner, klass))

# ===================== GLOBAL FELLOWSHIPS (109) =====================
# NOTE: framing copy, confirm programme specifics with the ISE team before publishing.
fel_hero=S.hero("Global Fellowships","The Global Fellowships Programme",
  "A programme that extends the ISE model beyond Ireland, connecting ambitious students with leading engineering teams internationally.",
  S.BTN_APPLY+' '+CALL, max_title="18ch")
fel_body=sec(f'''
<div class="ise-container">
  <div style="max-width:52ch;margin-bottom:2.25rem;"><p class="ise-eyebrow">Overview</p><h2>Global reach, the same immersive model</h2></div>
  <div style="display:grid;grid-template-columns:repeat(3,1fr);gap:1.5rem;">
    {S.card("International residencies","Opportunities to reside with partner engineering teams beyond Ireland.")}
    {S.card("A global network","Build relationships with companies and mentors across borders.")}
    {S.card("The ISE approach","The same learn-by-doing model, applied on an international stage.")}
  </div>
  <p class="ise-lead" style="margin-top:1.75rem;max-width:60ch;">Programme details are being confirmed, talk to the team to find out more.</p>
</div>''', "ise-band")
fel_cta=section(S.cta("Interested in the Fellowships?","Get in touch to learn more about international opportunities.",
  '<a class="ise-btn ise-btn--on-dark" href="https://outlook.office365.com/owa/calendar/ISERPCallBookingPage@ulcampus.onmicrosoft.com/bookings/" target="_blank" rel="noopener">Book a call</a>'))
S.assemble(109,"Global Fellowships","global-fellowships",[fel_hero,fel_body,fel_cta],menu_order=10)

# ===================== EDI SCHOLARSHIPS (110) =====================
edi_hero=S.hero("Scholarships","€10,000 EDI Scholarships",
  "Equity, Diversity & Inclusion scholarships help widen who gets to take part in ISE, supporting talented students from under-represented backgrounds.",
  '<a class="ise-btn ise-btn--primary" href="https://www.ul.ie/study/undergraduate/immersive-software-engineering-bsc-or-msc" target="_blank" rel="noopener">How to apply</a> '+CALL, max_title="16ch")
edi_body=sec(f'''
<div class="ise-container">
  <div style="max-width:52ch;margin-bottom:2rem;"><p class="ise-eyebrow">The scholarships</p><h2>Support to help you take part</h2></div>
  <div style="display:grid;grid-template-columns:repeat(3,1fr);gap:1.5rem;">
    <div>{S.stat("€10k","per scholarship")}</div>
    <div>{S.stat("Each year","new awards")}</div>
    <div>{S.stat("EDI","widening participation")}</div>
  </div>
  <p class="ise-lead" style="margin-top:1.75rem;max-width:62ch;">Scholarships are awarded to help talented students from under-represented backgrounds join ISE. Eligibility and application details are confirmed each year, ask us if you think you may be eligible.</p>
</div>''', "ise-band")
edi_cta=section(S.cta("Apply for ISE","Add CAO code LM173 to your application, and talk to us about EDI support.",
  '<a class="ise-btn ise-btn--on-dark" href="https://www.ul.ie/study/undergraduate/immersive-software-engineering-bsc-or-msc" target="_blank" rel="noopener">Apply, LM173</a> '+CALL))
S.assemble(110,"EDI Scholarships","edi-scholarships",[edi_hero,edi_body,edi_cta],menu_order=11)

# ===================== SCHOOLS (111) =====================
# Content from software-engineering.ie/schools/ (schools and outreach programme).
_SCH_BOOK = 'mailto:ISE@ul.ie?subject=Schools%20outreach%20enquiry'
sch_hero=S.hero("For Schools","Schools and outreach",
  "We run talks, workshops and activities for second-level students, teachers and guidance counsellors, giving students a real sense of what a career in software engineering looks like and how ISE gets them there.",
  f'<a class="ise-btn ise-btn--primary" href="{_SCH_BOOK}">Book an outreach activity</a> <a class="ise-btn ise-btn--ghost ise-btn--on-dark" href="/course">Course details</a>',
  max_title="18ch")

sch_intro=sec('''
<div class="ise-container ise-prose" style="max-width:64ch;">
  <p class="ise-eyebrow">What we do</p>
  <h2>Bringing software engineering to your classroom</h2>
  <p>At Immersive Software Engineering we have built a set of bespoke talks, workshops and activities for second-level students, teachers and guidance counsellors. The aim is to show students what a career in software engineering really involves, and how ISE can start them on that path through learning by doing.</p>
  <p>We are happy to come to you, run a session online, or host your class at the ISE studio at the University of Limerick, where your students can meet our staff and the students already on the programme.</p>
</div>''')

sch_ways=sec(f'''
<div class="ise-container">
  <div style="max-width:54ch;margin-bottom:2rem;"><p class="ise-eyebrow">Three ways to get involved</p><h2>Whatever suits your school</h2></div>
  <div style="display:grid;grid-template-columns:repeat(3,1fr);gap:1.5rem;">
    {S.card("We visit your school","An in-person talk or workshop for your students and teachers, built around what a software engineering career looks like today.")}
    {S.card("An online session","A live online session for students and teachers, easy to fit into a class period from anywhere in the country.")}
    {S.card("Visit the ISE studio","Bring a class to the ISE studio at UL to meet our staff and current students and see how the programme works.")}
  </div>
</div>''', "ise-band")

sch_who=sec(f'''
<div class="ise-container">
  <div style="max-width:54ch;margin-bottom:2rem;"><p class="ise-eyebrow">Who it's for</p><h2>Students, teachers and guidance counsellors</h2></div>
  <div style="display:grid;grid-template-columns:repeat(3,1fr);gap:1.5rem;">
    {S.card("Second-level students","Transition Year, fifth year and sixth year students who are curious about building software, whatever their points.")}
    {S.card("Teachers and guidance counsellors","A clear picture of the programme and the entrance submission, so you can guide students who would thrive on it.")}
    {S.card("Sixth years applying","For students applying this year we can walk through the CAO route, the entrance submission and what we look for.")}
  </div>
  <div style="margin-top:1.75rem;display:flex;flex-wrap:wrap;gap:.75rem;"><a class="ise-btn ise-btn--ghost" href="/course">Course details →</a> <a class="ise-btn ise-btn--ghost" href="/why-ise">Why ISE →</a></div>
</div>''')

sch_booking=sec('''
<div class="ise-container">
  <div style="max-width:60ch;"><p class="ise-eyebrow">Book an activity</p><h2>Arrange a talk, workshop or visit</h2>
  <p class="ise-lead">To enquire about an information session or workshop, fill in the form below. It reaches our Public Engagement Officer, Gillian Place, and a few details help us tailor the session to your students.</p></div>
</div>''', "ise-band")
sch_form=section_of(shortcode_widget("[ise_schools_form]"), css_classes="ise-band")

sch_visit=sec('''
<div class="ise-container">
  <div style="max-width:54ch;margin-bottom:1.5rem;"><p class="ise-eyebrow">Where we are</p><h2>Visit the ISE studio at UL</h2>
  <p class="ise-lead">The ISE studio is at the University of Limerick in Castletroy. We would be glad to host your class.</p></div>
  <p style="color:var(--ink-70);">University of Limerick, Castletroy, Limerick, V94 Y985.</p>
  <div style="margin-top:1rem;"><a class="ise-btn ise-btn--ghost" href="https://maps.google.com/?q=University+of+Limerick" target="_blank" rel="noopener">Get directions →</a></div>
</div>''')

sch_cta=section(S.cta("Invite ISE to your school","Arrange a talk, an online session or a studio visit for your students.",
  f'<a class="ise-btn ise-btn--on-dark" href="{_SCH_BOOK}">Book an outreach activity</a>'))

S.assemble(111,"For Schools","schools",
  [sch_hero,sch_intro,sch_ways,sch_who,sch_booking,sch_form,sch_visit,sch_cta],menu_order=12)

# ===================== BECOME A PARTNER (112) =====================
par_hero=S.hero("Partner with ISE","Become a residency partner",
  "Host ISE students as paid contributors on your engineering team, and meet ambitious talent years before the graduate market does.",
  '<a class="ise-btn ise-btn--primary" href="https://outlook.office365.com/owa/calendar/ISERPCallBookingPage@ulcampus.onmicrosoft.com/bookings/" target="_blank" rel="noopener">Book a call</a> <a class="ise-btn ise-btn--ghost ise-btn--on-dark" href="/companies">How residencies work</a>',
  max_title="18ch")
par_body=sec(f'''
<div class="ise-container">
  <div style="max-width:52ch;margin-bottom:2.25rem;"><p class="ise-eyebrow">Why partner</p><h2>A strong route to great engineers</h2></div>
  <div style="display:grid;grid-template-columns:repeat(3,1fr);gap:1.5rem;">
    {S.card("Real contribution","Students join your team as paid contributors on real work for three to six months.")}
    {S.card("Fully supported","Academic mentors and a learning framework wrap around every placement.")}
    {S.card("Build your pipeline","Residencies are one of the best ways to hire, because you've already worked together.")}
  </div>
</div>''', "ise-band")
par_wall=sec(f'''
<div class="ise-container">
  <div style="max-width:56ch;margin-bottom:1.5rem;"><p class="ise-eyebrow" style="color:#8fe3b0;">In good company</p><h2 style="color:#fff;">Join our network of partners</h2></div>
  {S.partner_wall()}
</div>''', "ise-band--heritage")
par_cta=section(S.cta("Talk to our residency team","Tell us about your team and we'll find the right fit.",
  '<a class="ise-btn ise-btn--on-dark" href="https://outlook.office365.com/owa/calendar/ISERPCallBookingPage@ulcampus.onmicrosoft.com/bookings/" target="_blank" rel="noopener">Book a call</a>'))
S.assemble(112,"Become a partner","become-a-partner",[par_hero,par_body,par_wall,par_cta],menu_order=13)

# ===================== PRIVACY (113) =====================
# NOTE: placeholder, replace with the approved UL/ISE privacy notice before publishing.
pri_hero=S.hero("Privacy","Privacy notice",
  "How we handle your information when you use this site or apply to ISE.", '', max_title="16ch")
pri_body=sec('''
<div class="ise-container ise-prose">
  <p>Immersive Software Engineering is part of the University of Limerick. Your personal data is processed in line with the University of Limerick's data protection policies and privacy notices.</p>
  <p>This page is a placeholder. The published site should link to, or reproduce, the University of Limerick's official data protection notice and any ISE-specific privacy statement approved by the University.</p>
  <p style="margin-top:1.25rem;"><a class="ise-btn ise-btn--ghost" href="https://www.ul.ie/corporatesecretary/data-protection" rel="noopener">UL data protection →</a></p>
</div>''', "ise-band")
S.assemble(113,"Privacy","privacy",[pri_hero,pri_body],menu_order=20)

print("extra pages built: global-fellowships, edi-scholarships, schools, become-a-partner, privacy")

# ===================== TEAM (122) =====================
team_hero=S.hero("The team","Meet the ISE team",
  "The people behind Immersive Software Engineering, teaching, mentoring and connecting students with residency partners.",
  '<a class="ise-btn ise-btn--primary" href="https://www.ul.ie/study/undergraduate/immersive-software-engineering-bsc-or-msc" target="_blank" rel="noopener">Programme details on ul.ie</a>', max_title="18ch")

# Tuple shape: (name, role_or_None, linkedin_or_None, photo_or_None).
# Photos live in assets/photos as team-<slug>.jpg; a missing photo renders an
# initials monogram until the headshot is supplied.
_DIRECTOR=[
  ("Dr Mark Burkley","Programme Director","https://www.linkedin.com/in/mark-burkley-a881925/","team-mark-burkley.jpg"),
]
_RESIDENCY=[
  ("Gillian (Bromell) Place","Public Engagement Officer","https://www.linkedin.com/in/gillian-place-0855549/","team-gillian-place.jpg"),
  ("Philip Clarke","Business Development Manager","https://www.linkedin.com/in/philipclarke2/","team-philip-clarke.jpg"),
  ("Mark O'Neill","Industry Coordinator","https://www.linkedin.com/in/mark-o-neill-256a02129/","team-mark-oneill.jpg"),
]
_FACULTY=[
  ("Dr Birgit Penzenstadler",None,"https://www.linkedin.com/in/birgit-penzenstadler/","team-birgit-penzenstadler.jpg"),
  ("Dr Roisin Lyons",None,"https://www.linkedin.com/in/roislyons/","team-roisin-lyons.jpg"),
  ("Prof. Chris Exton",None,None,"team-chris-exton.jpg"),
  ("Dr Salaheddin Alakkari",None,"https://www.linkedin.com/in/salaheddin-alakkari-7147a269/","team-salaheddin-alakkari.jpg"),
  ("Dr Marie Travers",None,None,"team-marie-travers.jpg"),
  ("Dr James Patten",None,"https://www.linkedin.com/in/jamesvpatten/","team-james-patten.jpg"),
  ("John Savage",None,"https://www.linkedin.com/in/johnsavage-softwarestrategist/","team-john-savage.jpg"),
  ("Eoin O'Brien",None,"https://www.linkedin.com/in/eoin-obrien/","team-eoin-obrien.jpg"),
]
_STAFF=[
  ("Alison McDevitt","Senior Administrator","https://www.linkedin.com/in/alison-mcdevitt-ba402264/","team-alison-mcdevitt.jpg"),
  ("Ellen Fitzgerald","Administrator","https://www.linkedin.com/in/ellen-fitzgerald-b0139a27a/","team-ellen-fitzgerald.jpg"),
]
_PROFESSIONAL = _RESIDENCY + _STAFF
team_director=sec(S.people("Leadership","Programme Director",_DIRECTOR,cols3=True))
team_faculty=sec(S.people("Teaching and research","Faculty",_FACULTY),"ise-band")
team_professional=sec(S.people("Residencies and operations","Professional Team",_PROFESSIONAL,cols3=True))
team_cta=section(S.cta("Talk to the ISE team","Book a call about the programme, residencies or partnerships.",
  '<a class="ise-btn ise-btn--on-dark" href="https://www.ul.ie/study/undergraduate/immersive-software-engineering-bsc-or-msc" target="_blank" rel="noopener">Contact via ul.ie</a>'))
S.assemble(122,"Team","team",[team_hero,team_director,team_faculty,team_professional,team_cta],menu_order=15)


print("team page added")
