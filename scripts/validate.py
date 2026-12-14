""" Check every risk file in risks/ against schema/risk.schema.json.    
Exit code 0 = all valid, 1 = at least on problem. CI uses the exit code to decide
between a green tick and a red cross. """

import glob
import json
import sys

import yaml
from jsonschema import Draft202012Validator

# 1. Load the rules
with open("schema/risk.schema.json") as f:
    schema = json.load(f)
validator = Draft202012Validator(schema)

problems = 0 

# 2. Check each risk file in turn
for path in sorted(glob.glob("risks/*.yaml")):
    with open(path) as f:
        risk = yaml.safe_load(f)
    
    # YAML turns 2027-03-31 into a date object, but JSON Schema only
    # understands text. Round-tripping through JSON turns dates into text.
    risk = json.loads(json.dumps(risk, default=str))


    errors = list(validator.iter_errors(risk))
    if errors:
        print(f"FAIL {path}")
        for e in errors:
            where = "/".join(str(p) for p in e.path) or "(top level)"
            print(f"  {where}: {e.message}")
        problems += len(errors)
    else:
        print(f"ok {path}")

# 3. Summary and exit code
print()
if problems:
    print(f"{problems} problems found")
    sys.exit(1)
print("All risks valid")
