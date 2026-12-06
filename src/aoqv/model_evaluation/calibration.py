from dataclasses import dataclass
from pathlib import Path

import yaml


@dataclass
class CalibrationDecision:
    """
    Represents a calibration decision for a model-assisted evaluation.
    """

    accepted: bool
    requires_review: bool
    reason: str

    def __post_init__(self):
        if not isinstance(self.accepted, bool):
            raise TypeError("Accepted must be a boolean.")

        if not isinstance(self.requires_review, bool):
            raise TypeError("Requires review must be a boolean.")

        if not self.reason:
            raise ValueError("Reason must not be empty.")


class JudgeCalibrationPolicy:
    """
    Applies safeguards to model-assisted evaluation results.

    The calibration policy does not replace deterministic evaluation
    and does not make the final governance decision.
    """

    def __init__(self, config_path=None):
        if config_path is None:
            config_path = (
                Path(__file__).resolve().parents[1]
                / "config"
                / "model_evaluation.yaml"
            )

        with open(config_path, "r", encoding="utf-8") as file:
            config = yaml.safe_load(file) or {}
        calibration_config = (
            config
            .get("model_evaluation", {})
            .get("calibration", {})
        )

        self.minimum_confidence = float(
            calibration_config.get("minimum_confidence", 0.80)
        )

        self.require_deterministic_agreement = bool(
            calibration_config.get(
                "require_deterministic_agreement",
                True,
            )
        )

        self.require_review_on_disagreement = bool(
            calibration_config.get(
                "require_review_on_disagreement",
                True,
            )
        )

    def evaluate(
        self,
        model_risk: str,
        model_confidence: float,
        deterministic_risk: str,
    ) -> CalibrationDecision:
        model_risk = model_risk.upper()
        deterministic_risk = deterministic_risk.upper()

        if model_risk not in {"LOW", "MEDIUM", "HIGH"}:
            raise ValueError(
                "Model risk must be one of: LOW, MEDIUM, HIGH."
            )

        if deterministic_risk not in {"LOW", "MEDIUM", "HIGH"}:
            raise ValueError(
                "Deterministic risk must be one of: LOW, MEDIUM, HIGH."
            )

        if not 0.0 <= model_confidence <= 1.0:
            raise ValueError(
                "Model confidence must be between 0.0 and 1.0."
            )

        if model_confidence < self.minimum_confidence:
            return CalibrationDecision(
                accepted=False,
                requires_review=True,
                reason=(
                    "Model confidence is below the configured "
                    "minimum calibration threshold."
                ),
            )

        if (
            self.require_deterministic_agreement
            and model_risk != deterministic_risk
        ):
            return CalibrationDecision(
                accepted=False,
                requires_review=self.require_review_on_disagreement,
                reason=(
                    "Model-assisted evaluation disagrees with the "
                    "deterministic evaluator."
                ),
            )

        return CalibrationDecision(
            accepted=True,
            requires_review=False,
            reason=(
                "Model-assisted evaluation meets the configured "
                "confidence threshold and calibration requirements."
            ),
        )