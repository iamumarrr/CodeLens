"""Strategy orchestration."""
from .rules import DEFAULTS, LongMethodRule, GodClassRule, CouplingRule, DuplicateRule

class SmellDetector:
    """Compose independent rules."""
    def __init__(self, config=None, rules=None):
        self.config={**DEFAULTS, **(config or {})}
        if set(self.config)!=set(DEFAULTS) or any(type(v) is not int or v<1 for v in self.config.values()):
            raise ValueError('Thresholds must be known positive integers')
        self.rules=rules if rules is not None else [LongMethodRule(),GodClassRule(),CouplingRule(),DuplicateRule()]

    def detect(self, project):
        """Aggregate findings."""
        return [item for rule in self.rules for item in rule.detect(project,self.config)]
