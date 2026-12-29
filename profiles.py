"""One validated catalogue of switches for the compiled lab adapter."""

import re

DEFAULTS = dict(
    localPayments=False,
    earlyPayments=False,
    observeMercenaryPay=False,
    siegeProjection=False,
    protectRecruiters=False,
    protectFerries=False,
    heavyInfantrySchedule=False,
    archerReplacement="off",
    budgetAwareRecruitment=False,
    fieldStrengthOverride=False,
    observeFieldOverride=False,
    councilFleets=False,
    passengerFleet=False,
    observePassengerFleet=False,
    councilTax=False,
    councilDefence=False,
    observeCouncil=False,
    observeRecruitment=False,
    recoverFieldArmies=False,
    observeRecovery=False,
    immediateJoin=True,
    counterattack=True,
    siegeSurvival=0.55,
    siegeRetention=0.25,
    counterWin=0.35,
)
ARCHER_REPLACEMENTS = ("off", "heavy", "light-6000", "light-8000", "light-10000", "light-12000", "light-15000")
LEGACY = {
    "stock": {},
    "local": {"localPayments": True},
    "guard": dict(
        localPayments=True,
        siegeProjection=True,
        protectRecruiters=True,
        protectFerries=True,
    ),
}
NATIVE = (
    "baseline",
    "purse",
    "caution",
    "roles",
    "both",
    "specialists",
    "combined",
    "zero",
    "one",
)


def profiles(spec):
    choices = spec.get("profiles")
    if choices is None:
        if (
            spec["arms"] != list(LEGACY)
            or spec["control"] != "local"
            or "candidate" in spec
        ):
            raise ValueError("Provide named profiles and a candidate")
        choices = LEGACY
    arms = spec["arms"]
    if (
        not isinstance(choices, dict)
        or not isinstance(arms, list)
        or len(arms) != len(set(arms))
        or set(choices) != set(arms)
        or any(not re.fullmatch("[a-z][a-z0-9-]{0,40}", k) for k in arms)
    ):
        raise ValueError("Every arm must name a unique profile")
    control = spec["control"]
    candidate = spec.get("candidate", "guard")
    if control not in arms or candidate not in arms or control == candidate:
        raise ValueError("Choose distinct control and candidate arms")
    native = spec.get("openic2", ["baseline", "purse"])
    if (
        not isinstance(native, list)
        or len(native) != 2
        or native[0] == native[1]
        or any(a not in NATIVE for a in native)
    ):
        raise ValueError("Choose two different native OpenIC2 arms")
    result = {}
    for name, options in choices.items():
        if not isinstance(options, dict) or options.keys() - DEFAULTS.keys():
            raise ValueError(f"Unknown switch for {name}")
        for k, v in options.items():
            if k == "archerReplacement":
                if v not in ARCHER_REPLACEMENTS:
                    raise ValueError(f"Unknown archer replacement: {v}")
            elif isinstance(DEFAULTS[k], bool):
                if type(v) != bool:
                    raise ValueError(f"{k} needs a boolean")
            elif type(v) not in (int, float) or not 0 <= v <= 1:
                raise ValueError(f"{k} must be a probability")
        adaptive = sum(options.get(k, False) for k in ("budgetAwareRecruitment", "fieldStrengthOverride"))
        if adaptive and (adaptive > 1 or options.get("heavyInfantrySchedule") or options.get("archerReplacement", "off") != "off"):
            raise ValueError("Adaptive recruitment needs its own standing recruitment arm")
        if options.get("councilFleets") and options.get("passengerFleet"):
            raise ValueError("Choose one fleet decision policy")
        result[name] = DEFAULTS | options
    return result
