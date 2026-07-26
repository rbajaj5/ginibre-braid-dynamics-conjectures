import unittest

from src.literature_diagram_automation import (
    compare_gauss_codes,
    normalize_gauss_code,
    parse_caption_texttt_code_from_tex,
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

    def test_parse_caption_texttt_without_gauss_marker(self):
        tex = r"""
        \begin{figure}
        \includegraphics[height=7cm]{H}
        \caption{H: \texttt{-1 2 1 -2}}
        \end{figure}
        """
        self.assertEqual(
            parse_caption_texttt_code_from_tex(tex, "H"),
            [-1, 2, 1, -2],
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

    def test_gauss_normalization_forgets_crossing_labels(self):
        self.assertEqual(
            normalize_gauss_code([-7, 12, 7, -12]),
            [-1, 2, 1, -2],
        )

    def test_gauss_comparison_allows_basepoint_and_reversal(self):
        reference = [1, -1, 2, -3, -2, 3]
        candidate = normalize_gauss_code(list(reversed(reference)))
        result = compare_gauss_codes(candidate, reference)
        self.assertTrue(result["equivalent"])
        self.assertTrue(result["orientation_reversed"])

    def test_gauss_comparison_exhausts_rotations_reversals_and_relabelings(self):
        reference = [1, -2, 3, -1, 2, -3]
        relabeling = {1: 9, 2: 4, 3: 7}
        relabeled = [
            (1 if value > 0 else -1) * relabeling[abs(value)]
            for value in reference
        ]
        for reversed_order in (False, True):
            ordered = (
                list(reversed(relabeled))
                if reversed_order
                else relabeled
            )
            for rotation in range(len(reference)):
                with self.subTest(
                    reversed_order=reversed_order,
                    rotation=rotation,
                ):
                    candidate = ordered[rotation:] + ordered[:rotation]
                    self.assertTrue(
                        compare_gauss_codes(candidate, reference)[
                            "equivalent"
                        ]
                    )

    def test_gauss_comparison_reports_global_sign_flip(self):
        reference = [1, -1, 2, -3, -2, 3]
        result = compare_gauss_codes([-value for value in reference], reference)
        self.assertFalse(result["equivalent"])
        self.assertTrue(result["global_sign_flip"])


if __name__ == "__main__":
    unittest.main()
