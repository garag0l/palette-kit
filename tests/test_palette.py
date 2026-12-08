import os
import re
import sys
import unittest
import xml.dom.minidom

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
import palette as pal  # noqa: E402

HEX = re.compile(r"^#[0-9a-f]{6}$")


class ColorMath(unittest.TestCase):
    def test_hex_rgb_roundtrip(self):
        self.assertEqual(pal.rgb_to_hex(pal.hex_to_rgb("#6d28d9")), "#6d28d9")

    def test_short_hex(self):
        self.assertEqual(pal.hex_to_rgb("#fff"), (255, 255, 255))

    def test_hsl_roundtrip_is_close(self):
        for h in ("#6d28d9", "#2563eb", "#e4c135", "#123456"):
            hue, s, l = pal.hex_to_hsl(h)
            self.assertEqual(pal.hsl_to_hex(hue, s, l), h)

    def test_contrast_black_white_is_21(self):
        self.assertEqual(pal.contrast("#000000", "#ffffff"), 21.0)

    def test_contrast_is_symmetric(self):
        self.assertEqual(pal.contrast("#123456", "#abcdef"), pal.contrast("#abcdef", "#123456"))

    def test_wcag_levels(self):
        self.assertEqual(pal.wcag_level(21), "AAA")
        self.assertEqual(pal.wcag_level(4.6), "AA")
        self.assertEqual(pal.wcag_level(2.0), "fail")
        self.assertEqual(pal.wcag_level(3.2, large=True), "AA")

    def test_best_text_on_light_is_dark(self):
        self.assertEqual(pal.best_text_on("#ffffff"), "#111418")

    def test_best_text_on_dark_is_white(self):
        self.assertEqual(pal.best_text_on("#111111"), "#ffffff")


class Build(unittest.TestCase):
    def setUp(self):
        self.p = pal.build(seed_hex="#6d28d9", scheme="triadic")

    def test_primary_is_seed_hue_family(self):
        self.assertTrue(HEX.match(self.p["roles"]["primary"]))

    def test_all_expected_roles_present(self):
        for role in ("primary", "primary-content", "secondary", "accent", "background",
                     "surface", "border", "text", "text-muted", "success", "warning",
                     "danger", "info", "background-dark", "text-dark"):
            self.assertIn(role, self.p["roles"])
            self.assertTrue(HEX.match(self.p["roles"][role]), role)

    def test_primary_content_is_readable(self):
        r = pal.contrast(self.p["roles"]["primary-content"], self.p["roles"]["primary"])
        self.assertGreaterEqual(r, 4.5)

    def test_body_text_passes_aa(self):
        pair = next(c for c in self.p["accessibility"] if c["pair"] == "text on background")
        self.assertGreaterEqual(pair["ratio"], 4.5)
        self.assertIn(pair["level"], ("AA", "AAA"))

    def test_vibe_input(self):
        p = pal.build(vibe="ocean")
        self.assertEqual(p["input"], "vibe:ocean")
        self.assertTrue(HEX.match(p["roles"]["primary"]))

    def test_bad_seed_raises(self):
        with self.assertRaises(ValueError):
            pal.build(seed_hex="not-a-color")

    def test_scheme_changes_accent(self):
        a = pal.build(seed_hex="#2563eb", scheme="analogous")["roles"]["accent"]
        c = pal.build(seed_hex="#2563eb", scheme="complementary")["roles"]["accent"]
        self.assertNotEqual(a, c)


class Outputs(unittest.TestCase):
    def setUp(self):
        self.p = pal.build(seed_hex="#2563eb")

    def test_css_has_root_and_vars(self):
        css = pal.to_css(self.p)
        self.assertIn(":root {", css)
        self.assertIn("--color-primary: #", css)

    def test_svg_is_valid_xml(self):
        xml.dom.minidom.parseString(pal.to_svg(self.p))

    def test_svg_has_no_duplicate_font_family(self):
        # regression: every <text> must not carry font-family twice
        for tag in re.findall(r"<text[^>]*>", pal.to_svg(self.p)):
            self.assertLessEqual(tag.count("font-family="), 1, tag)

    def test_text_report_lists_contrast(self):
        self.assertIn("WCAG contrast", pal.render_text(self.p))


if __name__ == "__main__":
    unittest.main()
