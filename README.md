# Workshop returns and requests manager

An independent Python demonstrator of a workshop stock decision workflow. It models how returns can be routed to workshop stock, consolidation, samples, discard, or a warehouse. Requests can be fulfilled locally or routed to the warehouse.

The rules are configurable and return a proposed decision without mutating stock. The demo uses an invented material, quantities and thresholds. It does not reproduce the original company's catalog, workbook, routes, or operational settings.

## Run locally

Requires Python 3.12. All modules use the standard library.

    python demo.py
    python -m unittest -v

The tests cover decision precedence, threshold boundaries, stock availability, and invalid input. This repository implements the decision concept independently. The internal web application and integrations are outside its scope.
