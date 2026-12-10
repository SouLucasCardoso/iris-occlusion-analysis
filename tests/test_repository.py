"""Meaningful checks of the public study record, using only the standard library."""
from pathlib import Path
import importlib.util
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))


def load_script(name):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class PublicationRecordTests(unittest.TestCase):
    def test_aggregate_tables_match_all_63_original_count_records(self):
        module = load_script("summarize_results")
        grid, records = module.load_verified_grid()
        self.assertEqual(len(records), 63)
        self.assertEqual(records[("original", 0)]["counts"]["correct"], 443)
        self.assertEqual(records[("original", 0)]["counts"]["false_accepts"], 63)

    def test_frontier_uses_first_failure_and_main_marginal_criteria(self):
        module = load_script("summarize_results")
        grid, _ = module.load_verified_grid()
        self.assertEqual(module.passing_frontier(grid, "upper"), 100)
        self.assertEqual(module.passing_frontier(grid, "lower"), 99)
        altered = {k: dict(v) for k, v in grid.items()}
        altered[0]["upper_tar"] = "0.5"
        self.assertIsNone(module.passing_frontier(altered, "upper"))

    def test_published_30_percent_results_preserve_position_effect(self):
        module = load_script("summarize_results")
        _, records = module.load_verified_grid()
        upper = records[("oclusao_superior", 30)]["counts"]
        lower = records[("oclusao_inferior", 30)]["counts"]
        self.assertEqual((upper["correct"], upper["false_accepts"]), (340, 153))
        self.assertEqual((lower["correct"], lower["accepted"], lower["false_accepts"]), (163, 157, 253))

    def test_path_resolution_preserves_legacy_protocol_locations(self):
        from project_paths import repository_path
        self.assertEqual(repository_path("outputs/run/CONCLUIDO.json"), ROOT / "results/run/CONCLUIDO.json")
        self.assertEqual(repository_path("avaliar_candidato_congelado.py"), ROOT / "src/avaliar_candidato_congelado.py")
        self.assertEqual(repository_path("data/modelos/example.pt"), ROOT / "data/modelos/example.pt")
        self.assertEqual(repository_path("criterios_prontidao_anomalias.json"), ROOT / "configs/clinical-readiness.json")
        self.assertEqual(repository_path(ROOT / "data/example"), ROOT / "data/example")

    def test_public_documentation_has_no_broken_local_links(self):
        result = load_script("check_repository").check()
        self.assertEqual(result["errors"], [])


if __name__ == "__main__":
    unittest.main()
