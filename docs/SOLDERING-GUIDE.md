# Soldering guide for future electronics projects

Logged 2026-12-01 from a question by the owner ("what is the most ideal solder type for a build like this?").
General hobby knowledge (typical values, no datasheet checked), not specific to one product.

## Best general-purpose solder

**63/37 (or 60/40) tin-lead, rosin core, 0.8 mm.**

- 63/37 is eutectic: melts at about 183 C and goes straight from liquid to solid, so joints set sharply and come out shiny, even with a basic fixed-temperature iron. 60/40 is nearly the same but passes through a short pasty stage.
- Contains lead: ventilate and wash hands after.

| Diameter | Use |
|---|---|
| 0.5 to 0.6 mm | Fine SMD work, small pads |
| 0.8 mm | Best all-round choice for hobby boards |
| 1.0 mm | Big pads, thick wire, switch legs (fine for this keyboard, a bit chunky for small parts) |

## Flux type on the core

| Flux | Notes |
|---|---|
| No-clean | Most convenient: residue is harmless, cleaning optional. Best pick for future rolls |
| RMA | Mild, cleaning recommended |
| RA | Most aggressive, solders easily, residue should be cleaned with isopropyl alcohol (the owner's Vonder 63x37 `Fluxo RA` roll) |

## Lead-free option

SAC305 (Sn96.5 / Ag3 / Cu0.5) or Sn99.3 / Cu0.7. Melts at about 217 to 227 C, so it needs a temperature-controlled iron (around 350 C). Joints look duller and it is harder to work with. Choose it only if lead is a problem (for example selling or gifting the device).

## What the owner has and what to consider buying

| Item | Status |
|---|---|
| Solder 63/37, 1 mm, RA core (Vonder, 25 g) | Owned; fine for now |
| Soldering iron (fixed temperature, no control) | Owned |
| No-clean liquid flux | Owned (tiny amount only; never pour on switch legs) |
| Wire strippers, multimeter, heat-shrink, hot glue | Owned |
| Solder wick (braid) | Not owned; useful to fix bridges and filled holes |
| No-clean 0.8 mm solder roll | Suggested next purchase |
| Isopropyl alcohol (90% or higher) and a small brush or lint-free swab | Suggested, needed to clean RA residue |
| Brass wool tip cleaner and tip tinner | Suggested, keeps the tip wetting well |
| Temperature-controlled iron (adjustable, about 300 to 350 C) | Suggested upgrade, needed for lead-free |
| Third hand or PCB holder, fine tweezers, flush cutters | Suggested |
| Fume fan or open window, safety glasses | Suggested |

## Candidate purchase: DS Tools 0.8 mm tube (checked 2026-12-02)

Brazilian marketplace listing, "Tubo De Solda Em Fio 0,8mm Best 183msx08", R$ 21.73 at the time, sold by DS TOOLS. Data below is the seller's listing text (not yet checked against the tube label):

| Field | Value |
|---|---|
| Alloy | Sn63Pb37 (63/37 tin-lead) |
| Diameter | 0.8 mm |
| Flux content | 2.4% (a normal amount for a rosin core) |
| Flux type (no-clean, RMA or RA) | Not stated: unknown, so clean with isopropyl alcohol until the tube label says no-clean |

Verdict: fits the recommendation above (63/37, 0.8 mm). Confirm the alloy and flux type on the tube label when it arrives. Optional: the owner's Vonder 1 mm roll already works for keyboards.

## Quick rules

- Tin the tip, heat the joint (pad and pin together), feed solder to the joint and not to the tip, remove solder first and then the iron.
- A good joint is shiny and shaped like a small cone. Dull and grainy means a cold joint: reheat it.
- Clean RA residue with isopropyl alcohol, especially between close pads (RP2040 pads are 2.54 mm apart).
