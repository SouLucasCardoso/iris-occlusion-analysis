"""Entrada curta agendada, sem janela e sem uso de GPU."""
from project_paths import PROJECT_ROOT, SOURCE_DIR, TESTS_DIR, repository_path
from contextlib import redirect_stdout, redirect_stderr
from pathlib import Path
import traceback

ROOT = PROJECT_ROOT

if __name__ == '__main__':
    out = ROOT/'results/sam31_iris_adaptacao_2026-11-03/sensibilidade_referencia'
    out.mkdir(exist_ok=True)
    with (out/'observador.log').open('a', encoding='utf-8', buffering=1) as log:
        with redirect_stdout(log), redirect_stderr(log):
            try:
                import analisar_sensibilidade_referencia_area
                analisar_sensibilidade_referencia_area.render()
            except BaseException:
                traceback.print_exc()
                raise
