import json
import shutil
from pathlib import Path


def load_json(path: Path):
    if not path.exists():
        return None
    with path.open(encoding="utf-8") as json_file:
        return json.load(json_file)


def main():
    eval_path = Path("metrics/eval_metrics.json")
    best_path = Path("metrics/best_metrics.json")
    model_path = Path("models/random_forest.pkl")
    prod_model_path = Path("models/production_model.pkl")

    if not eval_path.exists() or not model_path.exists():
        print("Aucun modèle ou métrique trouvé. Déploiement ignoré.")
        return

    current_metrics = load_json(eval_path)
    current_acc = float(current_metrics.get("accuracy_full_data", 0.0))

    best_metrics = load_json(best_path)
    best_acc = (
        -1.0
        if best_metrics is None
        else float(best_metrics.get("best_accuracy_full_data", 0.0))
    )

    print(
        f"Accuracy actuelle : {current_acc:.4f} | "
        f"Meilleure précédente : {best_acc:.4f}"
    )

    if current_acc > best_acc or not prod_model_path.exists():
        prod_model_path.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(model_path, prod_model_path)

        new_best = {
            "best_accuracy_full_data": current_acc,
            "source_eval_metrics": eval_path.as_posix(),
            "source_model": model_path.as_posix(),
        }
        best_path.parent.mkdir(parents=True, exist_ok=True)
        with best_path.open("w", encoding="utf-8") as best_file:
            json.dump(new_best, best_file, indent=4)

        print("Nouveau meilleur modèle déployé en production.")
    else:
        print("Accuracy non améliorée. Aucun déploiement effectué.")


if __name__ == "__main__":
    main()
