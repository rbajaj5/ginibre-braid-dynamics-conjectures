import unittest

from src.literature_diagram_automation import (
    parse_gauss_code_from_tex,
    validate_gauss_code,
)


class LiteratureDiagramAutomationTests(unittest.TestCase):
    def test_parse_gauss_code_from_tex(self):
        tex = r"""
        \includegraphics[width=\textwidth]{D3}
        \caption{Fixture. Gauss code: \texttt{1 -2 3 -1 2 -3}}
        """
        self.assertEqual(
            parse_gauss_code_from_tex(tex, "D3"),
            [1, -2, 3, -1, 2, -3],
        )

    def test_valid_signed_gauss_code(self):
        result = validate_gauss_code([1, -2, 3, -1, 2, -3], 3)
        self.assertTrue(result["valid"])

    def test_parse_bare_gauss_code_from_tex(self):
        tex = r"""
        \includegraphics[height=6cm]{D3}
        \caption{Fixture. Gauss code: 1 -2 3 -1 2 -3 \label{fig:d3}}
        """
        self.assertEqual(
            parse_gauss_code_from_tex(tex, "D3"),
            [1, -2, 3, -1, 2, -3],
        )

    def test_rejects_pdf_text_extraction_artifact(self):
        result = validate_gauss_code(
            [1, -2, 3, -1, 2, -3, 14],
            3,
        )
        self.assertFalse(result["valid"])
        self.assertFalse(result["count_ok"])
        self.assertEqual(result["extra_labels"], [14])

    def test_rejects_same_sign_visits(self):
        result = validate_gauss_code([1, -2, 3, 1, 2, -3], 3)
        self.assertFalse(result["valid"])
        self.assertFalse(result["opposite_signs_ok"])


if __name__ == "__main__":
    unittest.main()
