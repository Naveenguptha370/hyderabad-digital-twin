"""CLI script to train and persist all Scikit-learn smart-city models."""

import json

from app.ml.model_registry import get_model_registry


def main() -> None:
    registry = get_model_registry()
    status = registry.train_all(hours=96)
    print(json.dumps(status, indent=2))


if __name__ == "__main__":
    main()
