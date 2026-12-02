from dataclasses import asdict
from json import dumps

from decision import Material, decide_request, decide_return


if __name__ == "__main__":
    synthetic = Material(active=True, available=7, workshop_limit=12)
    print(dumps({
        "synthetic": True,
        "material": "DEMO-COMPONENT",
        "return": asdict(decide_return(synthetic, 6)),
        "request": asdict(decide_request(synthetic, 4)),
    }, indent=2))
