# Before harvest | قبل الحصاد

[Try the Arabic edition](https://mustafa-elsherif.github.io/QamhBalance/harvest.html) · [Mobile view](images/harvest-390.jpg) · [Executable notebook](../notebooks/04-regional-floor.ipynb)

![Regional coverage experiment](images/harvest-1280.jpg)

## Question

Storage has to be placed before output is known. How much coverage can be guaranteed to all four reporting regions under an assumed range of new-land production? The original utility model rewards coverage across individual zones. This model maximizes a conservative floor across regions. A region can benefit while a zone loses capacity.

## Method

Inspired by [Radunović and Le Boudec on max-min fairness](https://infoscience.epfl.ch/server/api/core/bitstreams/c3aef59a-9e59-4753-bcec-5340b9821a15/content), this experiment uses a discrete prefix search. It adds a certificate and an independent mixed-integer check to the [Egyptian wheat snapshot](DATA.md). It does not claim a new fairness algorithm.

For published zone output q and new-land production n, define L = q − s n and H = q + s n. The shock magnitude s ranges from zero to 0.30. For zone allocation x and module capacity B, credit min(Bx,L) tonnes. The regional certificate is the sum of credited tonnes divided by the sum of H. Its numerator is a lower bound and denominator an upper bound throughout the stated box. They may not be reached together. This is deliberately conservative and need not equal the true worst-case ratio.

The incremental credited capacity in each zone is non-increasing. Thus each region's best capacity for k units is a prefix of descending marginal gains. Ties favor the highest lower output divided by one plus prior units. For a proposed floor, binary search each region's prefix for the first sufficient module count. A floor is feasible precisely when these counts sum to no more than the budget. Enumerating the attained fractions finds the exact best certificate. Leftover modules go to the lowest current regional score. Fractions are compared exactly before display rounding.

The reference allocates according to nominal zone output with largest-remainder rounding, then evaluates under the same bounds. See [implementation](../lab/floor.py) and [independent formulation](../tests/test_floor.py). The latter maximizes the shared floor with integer lot counts and continuous credited tonnes constrained separately by installed capacity and low output.

## What changed

The default of 60 ten-thousand-tonne modules with ±20% new-land uncertainty improves the floor from 5.265% to 5.921%. Both credit 600,000 tonnes. The optimized allocation places 26, 10, 15 and 9 modules in Lower, Middle, Upper Egypt and Outside the Valley respectively. It makes no claim of adding 600,000 tonnes to Egypt's actual storage.

The certificate improves in 324 of 348 grid settings and ties in the rest. This is an in-objective optimization check on fixed data, **not** out-of-sample validation. The solver agrees on four representative settings. No existing inventories, procurement, siting, logistics or costs are modeled. The underlying single season cannot establish future probability distributions.

## Reproduce

From the repository root follow [setup](RUNBOOK.md), run python -m lab.floor and python -m unittest discover -s tests. The new browser application uses web/floor.json. Changing source data requires rebuilding both policy catalogs and rechecking the original national discrepancy.

## Image and type

[Wheat harvest – Egypt](https://commons.wikimedia.org/wiki/File:Wheat_harvest_-_Egypt.jpg) by Doaa Adel shows harvesting in Sharqia. The resized JPEG and its displayed crop retain [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The photograph illustrates the setting and was not used for estimation. Noto Naskh Arabic is served locally under the [SIL Open Font License](../web/naskh-LICENSE.txt).
