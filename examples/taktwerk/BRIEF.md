# Brief: Taktwerk website and practice app

We are Taktwerk, a small software company in Hamburg (Germany). Taktwerk is scheduling and treatment
documentation for physiotherapy practices (2 to 15 therapists). It replaces the paper appointment book,
the Excel sheet for prescriptions (Heilmittelverordnungen) and the handwritten treatment notes:
one calendar for all rooms and therapists, every prescription with its remaining sessions, short
treatment notes per session, reminders to patients by SMS, and billing data ready for the statutory
health insurance export.

Audience: practice owners (often therapists themselves, 30-55), front-desk staff, therapists who
document between two patients on a tablet. They are busy, not tech people, and sceptical of software
that costs them time.

We need three screens, desktop and mobile, as HTML pages in `design/screens/`:
1. landing.html - the public home page (what Taktwerk is and why a practice should switch; how a day
   with Taktwerk looks; prescriptions; documentation; data protection; prices teaser; a demo request).
2. pricing.html - plans by practice size (monthly or yearly), what is included, migration help, FAQ.
3. today.html - the app: the practice's day view after sign-in (calendar of rooms and therapists,
   the next patient with prescription status and remaining sessions, quick treatment note, open tasks).

Pages in German. We have no photos and no logo yet. Our reference images are in `refs/`
(see refs/NOTES.md). Please use the design skill installed in this project
(.claude/skills/quinsy-design) and follow it.
