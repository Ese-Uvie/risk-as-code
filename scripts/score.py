"""
Score every risk and compare its residual score with the risk appetite.

"""

import glob
import yaml

# Load the appetite thresholds and category levels
with open("appetite.yaml") as f:
    appetite = yaml.safe_load(f)

def score(s):
    """ Risk score = likelihood * impact. (1-25) """
    return s["likelihood"] * s["impact"]

def band(n):
    """ Turn a 1-25 score into a score for reports """
    if n >= 15:
        return "High"
    if n >= 8:
        return "Medium"
    return "Low"

breaches = 0
warnings = 0

print(f"{'ID':<7} {'Category':<20} {'Inherent':<9} {'Residual':<9} {'Band':<7} {'Limit':<6} Result")

print("-" * 80)

for path in sorted(glob.glob("risks/*.yaml")):
    with open(path) as f:
        risk = yaml.safe_load(f)

    inherent = score(risk["inherent"])
    residual = score(risk["residual"])

    # Look up this risk's appetite level, then that level's threshold
    level = appetite["categories"][risk["category"]]
    limit = appetite["thresholds"][level]

    if residual > limit:
        result = "ABOVE APPETITE"
        breaches += 1
    else:
        result = "within"

    print(f"{risk['id']:<7} {risk['category']:<20} {inherent:<9} {residual:<9} {band(residual):<7} {limit:<6} {result}")

    # Sanity check: residual can only be lower than inherent if a control actually works
    working = [c for c in risk["controls"] if c["status"] == "implemented"]
    if residual < inherent and not working:
        print("        WARNING: residual is lower than inherent but no control is implemented")
        warnings += 1

print()
print(f"{breaches} risk(s) above appetite, {warnings} warning(s)")

