import json
from pathlib import Path


def load_json(path):
    file_path = Path(path)
    if not file_path.exists():
        return {}
    with file_path.open("r", encoding="utf-8") as file:
        return json.load(file)


def main():
    train_m = load_json("metrics/train_metrics.json")
    eval_m = load_json("metrics/eval_metrics.json")
    feat_imp = load_json("metrics/feature_importances.json")
    class_m = load_json("metrics/class_metrics.json")

    lines = ["# Rapport CML - Pipeline Iris", "", "## Résumé des métriques", ""]
    if train_m:
        lines += [
            "**Entraînement (test split)**",
            f"- Accuracy test : `{train_m.get('accuracy_test', 'N/A')}`",
            "",
        ]
    if eval_m:
        lines += [
            "**Évaluation (données complètes)**",
            f"- Accuracy full data : `{eval_m.get('accuracy_full_data', 'N/A')}`",
            "",
        ]

    lines += ["## Importances des variables", ""]
    if isinstance(feat_imp, list) and feat_imp:
        lines += ["| Feature | Importance |", "|---------|-----------:|"]
        for item in feat_imp:
            lines.append(f"| {item['feature']} | {item['importance']:.4f} |")
        lines.append("")

    lines += ["## F1-score par classe", ""]
    if isinstance(class_m, list) and class_m:
        lines += [
            "| Classe | Precision | Recall | F1 | Support |",
            "|--------|----------:|-------:|---:|--------:|",
        ]
        for item in class_m:
            lines.append(
                f"| {item['class']} | {item['precision']:.3f} | "
                f"{item['recall']:.3f} | {item['f1']:.3f} | {item['support']} |"
            )
        lines.append("")

    report_path = Path("reports/cml_report.md")
    report_path.parent.mkdir(exist_ok=True)
    report_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Rapport CML généré dans {report_path}")


if __name__ == "__main__":
    main()
