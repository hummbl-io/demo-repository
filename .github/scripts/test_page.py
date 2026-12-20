import unittest

from check_page import check_page


class DemoPageTests(unittest.TestCase):
    def test_optional_end_tags(self):
        check_page("<h1>Demo</h1><ul><li>A<li>B</ul>")

    def test_void_elements(self):
        for br in ("<br>", "<br/>", "<br />"):
            check_page(f"<h1>Demo{br}</h1>")

    def test_nested_title(self):
        check_page("<h1><strong>Local</strong></h1>")

    def test_invalid_input(self):
        for page in ("<h1> </h1>", "<p>missing", "<h1>Demo</p>", "<h1>Demo"):
            with self.subTest(page=page), self.assertRaises(ValueError):
                check_page(page)
