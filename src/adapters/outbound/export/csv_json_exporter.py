from pathlib import Path

import pandas as pd

from src.domain.entities.prediction import Prediction


class CsvJsonExporter:
    """Export predictions to CSV or JSON files."""

    def export(self, predictions: list[Prediction], export_format: str, destination: str) -> str:
        frame = pd.DataFrame([prediction.__dict__ for prediction in predictions])
        path = Path(destination)
        path.parent.mkdir(parents=True, exist_ok=True)
        if export_format == "csv":
            frame.to_csv(path, index=False)
        elif export_format == "json":
            frame.to_json(path, orient="records", indent=2)
        else:
            raise ValueError("Unsupported export format")
        return str(path)
