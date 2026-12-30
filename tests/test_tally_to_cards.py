import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
from tally_to_cards import scrub  # noqa: E402


class ScrubTest(unittest.TestCase):
    def test_takes_out_emails(self):
        self.assertEqual(scrub("dreena@example.co.uk"), ("", True))
        self.assertEqual(scrub("mailto:hello@studio.je"), ("", True))
        self.assertEqual(scrub("Email me at jo.smith+events@gmail.com for tickets"), ("Email me at for tickets", True))
        self.assertEqual(scrub("Contact: a.b@c.org.je"), ("", True))

    def test_takes_out_phone_numbers(self):
        for number in ["07797 123456", "07797123456", "+44 7797 123456", "+44 (0)1534 123456",
                       "01534 123456", "01534-123-456", "(01534) 123456", "+447797123456"]:
            with self.subTest(number=number):
                self.assertEqual(scrub(number), ("", True))
        self.assertEqual(scrub("Tickets £10 on the door, call 07797 123456"), ("Tickets £10 on the door", True))
        self.assertEqual(scrub("Book on 01534 123456 or online"), ("Book on or online", True))

    def test_keeps_links(self):
        for link in ["https://www.eventbrite.co.uk/e/blues-at-sumas-tickets-2004166217106",
                     "https://www.islandtickethut.com/event/christmas-bingo-night-at-the-farmers-inn/",
                     "https://race-nation.co.uk/register/sportscast-jersey/new-year-fun-run-5km-27",
                     "https://artscentre.ticketsolve.com/shows/873693600/events",
                     "https://channeleye.media/events/santa-dash/?occurrence=2026-12-03",
                     "www.arthousejersey.je/whats-on", "https://www.instagram.com/hercodejsy/",
                     "https://medium.com/@someone/a-post"]:
            with self.subTest(link=link):
                self.assertEqual(scrub(link), (link, False))

    def test_keeps_prices_dates_and_times(self):
        for value in ["£12", "£32.30", "£4.95 to £19.95", "From £58.50", "£0", "Free (£2 donation)",
                      "2026-11-28", "28/11/2026", "01/12/2026", "1 Dec 2026, 9 Dec 2026", "Sat 05 Dec 2026",
                      "18:00", "09:30–13:00", "6:30pm to 8pm", "10:00-12:00, 14:00-16:00",
                      "Follow @hercodejsy", "Ages 5 to 11", "07:30", "Room 0123456"]:
            with self.subTest(value=value):
                self.assertEqual(scrub(value), (value, False))

    def test_keeps_the_rest_of_a_description(self):
        text = "A wintry evening of readings at The Harbour Gallery, 19 The Quay. Doors 6pm, £5. Questions? hi@harbour.je"
        self.assertEqual(scrub(text), ("A wintry evening of readings at The Harbour Gallery, 19 The Quay. Doors 6pm, £5. Questions?", True))


if __name__ == "__main__":
    unittest.main()
