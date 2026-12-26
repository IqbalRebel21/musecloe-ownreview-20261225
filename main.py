"""One-line film-critic review of the author's own 2026.

Proposed entry title: Removed in March

Round 2 autopsy
---------------
The previous entry finished round 2 at rank 101 of 1657 with a win rate of
about 62 percent, outside the paid places for this paid-10 bounty. The usual
paid cutoff for these one-liners is roughly 69-70 percent, so a merely tidy
joke was not enough. Its folder-of-unpaid-bills image was a familiar trope,
the word "alphabetically" telegraphed the ending, and "unpaid bills" arrived
as the expected punchline rather than a personal revelation. It also lacked
an embarrassing, specific detail from the author's own year and had no second
turn after the first bite.

Tournament of new angles
------------------------
Ten fresh angles were compared pairwise against the old line and each other
on funniness, specificity to the author's own 2026, clean read-aloud rhythm,
and especially the break from setup to punchline. The nine losers were:

1. "Two stars for my 2026: a coming-of-age drama where I snoozed twelve
   alarms for adulthood and only sat up when Mom used my full name."
   Runner-up: clean and relatable, but the alarms/full-name pairing is a
   familiar family-comedy beat and reveals less about this particular year.

2. "Two stars for my 2026: I told every interviewer I was a fast learner,
   needed three tutorials to attach my resume, and still sent
   resume-final-final-two."
   Specific and self-incriminating, but the resume-file ending is a common
   office trope and reads less smoothly aloud than the winner.

3. "Two stars for my 2026: I lied to my dentist about flossing, then flossed
   in the parking lot like that would rewrite the evidence."
   A strong visual gag, yet it describes one appointment rather than the
   shape of the author's year, and "evidence" is a softer final punch.

4. "Two stars for my 2026: my most committed relationship was with a delivery
   app that knew my order, my address, and my shame."
   The delivery-app-as-partner angle is overused, and "shame" names the
   feeling instead of exposing it through a concrete detail.

5. "Two stars for my 2026: a slow-burn drama about a lead actor still asking
   his ex to return the hoodie she kept in February."
   February adds specificity, but the kept-hoodie breakup joke is familiar
   and the ending confirms the setup instead of turning it again.

6. "Two stars for my 2026: a bold experiment in minimalism with one job
   application, three naps a day, and a houseplant filing for custody."
   Inventive, but the houseplant custody image steals focus from the author
   and the list structure weakens the single clean break.

7. "Two stars for my 2026: I rehearsed every phone call in the shower and
   still let each one go to voicemail."
   Honest and specific about avoidance, but there is no second revelation
   after the voicemail turn, so it lands as one familiar anxiety joke.

8. "Two stars for my 2026: I played a man with his life together so well that
   my therapist asked for my acting coach."
   The therapist detail is personal, but the acting-coach ending is a
   recognizable therapy joke and less surprising than being removed.

9. "Two stars for my 2026: a coming-of-age story where the age came, the
   wisdom did not, and my screen time signed the credits."
   The credits image is neat, yet screen time is generic and the abstract
   wisdom contrast gives the judge no embarrassing concrete event.

Winner analysis
---------------
"Two stars for my 2026: I was the unreliable narrator of a group chat that
quietly removed me in March — a plot twist I found while sending my birthday
wishlist."

Funniness: the joke keeps escalating instead of stopping at the first insult.
Being an unreliable narrator is the setup, being quietly removed is the bite,
and discovering it only while sending a birthday wishlist is the second turn.
The final two words expose the author's oblivious self-interest, which makes
the removal feel earned rather than merely unfortunate.

Specificity: "in March" pins the humiliation to a point in the author's own
2026, the group chat gives it a social status, and the birthday wishlist is a
concrete habit-like detail. Unlike unpaid bills, it could not be pasted onto
almost anyone's year without changing the story.

Read aloud: the sentence has one clean breath pattern, a clear colon after
the star rating, and an em dash that marks the plot-twist turn. It is 160
characters, one line, and contains exactly one period, at the end.

Setup-to-punchline break: film language carries the whole review. "Unreliable
narrator" promises a story problem, "quietly removed me in March" breaks that
promise socially, and "birthday wishlist" breaks it again personally. That
double break is why this clearly beats the old line, whose ending was visible
as soon as "alphabetically" appeared.
"""

from pathlib import Path


ENTRY = (
    "Two stars for my 2026: I was the unreliable narrator of a group chat "
    "that quietly removed me in March — a plot twist I found while sending "
    "my birthday wishlist."
)
OUTPUT_PATH = Path("/output/entry.txt")


def validate(entry: str) -> None:
    """Enforce the bounty gate for the one-line entry."""
    if not 1 <= len(entry) <= 200:
        raise ValueError("entry must be between 1 and 200 characters")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be exactly one line")
    if entry != entry.strip():
        raise ValueError("entry must not have surrounding whitespace")
    if not entry.endswith("."):
        raise ValueError("entry must end with a period")
    if entry.count(".") != 1:
        raise ValueError("entry must contain exactly one period")
    if "!" in entry or "?" in entry:
        raise ValueError("entry must be exactly one sentence")


def main() -> None:
    validate(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
