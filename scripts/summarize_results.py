"""Verify published aggregate counts and report the final controlled-occlusion grid."""
from pathlib import Path
import argparse
import csv
import json
import math

ROOT = Path(__file__).resolve().parents[1]
TABLE = ROOT / "results/grade_densa_analise_2026-11-08/tabela_completa.csv"
RECORDS = ROOT / "results/grade_densa_1a31_2026-11-08/resultados.json"
SIDES = {"upper": "oclusao_superior", "lower": "oclusao_inferior"}


def load_verified_grid():
    with TABLE.open(encoding="utf-8-sig", newline="") as handle:
        rows = list(csv.DictReader(handle))
    grid = {int(r["occlusion_percent"]): r for r in rows}
    if len(rows) != 32 or set(grid) != set(range(32)):
        raise ValueError("Expected control and all integer occlusions from 1 to 31.")
    records = json.loads(RECORDS.read_text(encoding="utf-8-sig"))
    keyed = {(r["condition"], r["loss_percent"]): r for r in records}
    expected = {("original", 0)} | {(side, n) for side in SIDES.values() for n in range(1, 32)}
    if len(records) != 63 or set(keyed) != expected:
        raise ValueError("The source records do not describe exactly 63 conditions.")
    for loss, row in grid.items():
        if int(row["nominal_support_percent"]) != 100 - loss:
            raise ValueError(f"Inconsistent support at {loss}% occlusion.")
        for side, condition in SIDES.items():
            counts = keyed[(condition, loss) if loss else ("original", 0)]["counts"]
            if counts["queries"] != 486 or counts["impostors"] != 7290:
                raise ValueError("A condition changed the primary denominators.")
            for metric, count, denominator in [
                ("rank1", "correct", 486), ("tar", "accepted", 486),
                ("far", "false_accepts", 7290), ("joint", "joint", 486),
            ]:
                actual = float(row[f"{side}_{metric}"])
                if not math.isclose(actual, counts[count] / denominator, rel_tol=0, abs_tol=1e-12):
                    raise ValueError(f"Table/count disagreement: {side}, {loss}, {metric}.")
    return grid, keyed


def passing_frontier(grid, side):
    last = None
    for loss in range(32):
        row = grid[loss]
        correct = round(float(row[f"{side}_rank1"]) * 486)
        accepted = round(float(row[f"{side}_tar"]) * 486)
        false_accepts = round(float(row[f"{side}_far"]) * 7290)
        if not (10 * correct >= 9 * 486 and 10 * accepted >= 9 * 486 and 100 * false_accepts <= 7290):
            break
        last = 100 - loss
    return last


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--plot", type=Path, help="Save point-estimate curves; does not recompute bootstrap intervals.")
    parser.add_argument("--json", action="store_true", help="Print a compact machine-readable verification.")
    args = parser.parse_args()
    grid, records = load_verified_grid()
    summary = {
        "conditions": len(records), "queries_per_condition": 486,
        "impostor_pairs_per_condition": 7290,
        "baseline_counts": records[("original", 0)]["counts"],
        "last_passing_preserved_percent": {s: passing_frontier(grid, s) for s in SIDES},
        "scope": "Aggregate consistency check; no neural inference or independent replication.",
    }
    if args.json:
        print(json.dumps(summary, ensure_ascii=False, indent=2))
    else:
        print("Final grid: 63 conditions; 486 queries and 7,290 non-mated pairs per condition.")
        print("Occlusion  Position  Rank-1 (%)  TAR (%)  FMR (%)")
        for loss in [0, 1, 10, 30, 31]:
            for side in SIDES:
                if not loss and side == "lower":
                    continue
                row = grid[loss]
                print(f"{loss:>8}%  {side:>8}  {100*float(row[side+'_rank1']):>10.2f}  "
                      f"{100*float(row[side+'_tar']):>7.2f}  {100*float(row[side+'_far']):>7.2f}")
        print("Last passing preserved area on the registered integer prefix:", summary["last_passing_preserved_percent"])
        print(summary["scope"])
    if args.plot:
        if args.plot.exists():
            raise SystemExit(f"Output already exists; choose another path: {args.plot}")
        import matplotlib.pyplot as plt
        fig, axes = plt.subplots(1, 2, figsize=(10, 4), constrained_layout=True)
        for ax, metric, label, target in [
            (axes[0], "rank1", "Rank-1 (%)", 90), (axes[1], "far", "FMR (%)", 1)
        ]:
            for side, color in [("upper", "#2166ac"), ("lower", "#b35806")]:
                ax.plot(range(32), [100 * float(grid[n][f"{side}_{metric}"]) for n in range(32)],
                        marker=".", color=color, label=side)
            ax.axhline(target, color="black", linestyle="--", linewidth=1, label="operational criterion")
            ax.set(xlabel="Occluded annotated area (%)", ylabel=label, xlim=(0, 31))
            ax.grid(alpha=.2)
            ax.legend()
        fig.suptitle("Controlled iris occlusion: point estimates from published aggregates")
        args.plot.parent.mkdir(parents=True, exist_ok=True)
        fig.savefig(args.plot, dpi=300)
        plt.close(fig)


if __name__ == "__main__":
    main()
