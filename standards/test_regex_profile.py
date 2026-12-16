import unittest
from validate import schema2020
from regex_profile import LETTER_PATTERN, normalize_patterns

class RegexProfileTests(unittest.TestCase):
    def test_exact_unicode_letter_positive_negative(self):
        schema={"pattern":LETTER_PATTERN}
        for data in ("Hello","πλ","漢字","𐐀"):
            self.assertTrue(schema2020(schema,data)["valid"],data)
        for data in ("123","a1","Ⅳ","a\n","a\u0301",""):
            self.assertFalse(schema2020(schema,data)["valid"],data)
    def test_property_pattern_and_additional_properties(self):
        schema={"type":"object","patternProperties":{LETTER_PATTERN:{"type":"number"}},"additionalProperties":False}
        self.assertTrue(schema2020(schema,{"π":1})["valid"])
        self.assertFalse(schema2020(schema,{"π":"x"})["valid"])
        self.assertFalse(schema2020(schema,{"123":1})["valid"])
    def test_preserve_literal_data(self):
        schema={"const":{"pattern":LETTER_PATTERN}}
        self.assertEqual(normalize_patterns(schema),schema)
        self.assertTrue(schema2020(schema,schema["const"])["valid"])
    def test_pointer_policy_and_unsupported_regex(self):
        with self.assertRaisesRegex(ValueError,"JSON pointer"):
            schema2020({"patternProperties":{LETTER_PATTERN:True},"$ref":"#/patternProperties"}, {})
        with self.assertRaisesRegex(ValueError,"same-document"):
            schema2020({"$ref":"./baseSchema"}, {})
        with self.assertRaises(Exception):
            schema2020({"pattern":r"\p{Number}"},"1")
    def test_unevaluated_uses_translated_pattern(self):
        schema={"allOf":[{"patternProperties":{LETTER_PATTERN:True}}],"unevaluatedProperties":False}
        self.assertTrue(schema2020(schema,{"π":1})["valid"])
        self.assertFalse(schema2020(schema,{"123":1})["valid"])
