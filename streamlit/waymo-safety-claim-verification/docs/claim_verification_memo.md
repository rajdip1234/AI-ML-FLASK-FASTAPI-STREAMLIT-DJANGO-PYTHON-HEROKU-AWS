# Policy Analysis Memo

**To:** Council Member  
**From:** Transportation Analyst  
**Subject:** Verification of the claim that driverless taxis have about 80% fewer airbag-deployment crashes  
**Data period:** Through June 2026

## Recommended wording

“In Waymo’s published collision comparison, its rider-only vehicles had about 82% fewer crashes involving an airbag deployment than the human-driver benchmark, over the same reported operating exposure.”

The supplied CSV3 reports an 81.75% reduction using the dynamic benchmark (95% CI: 76.60% to 86.02%) and a 79.77% reduction using the non-dynamic benchmark (95% CI: 74.07% to 84.50%). Both results reasonably support the phrase “about 80% fewer.”

## What the comparison measures

The analysis compares the rate of crashes involving an airbag deployment in any vehicle involved in the crash. It is not limited to airbags in the Waymo vehicle. CSV3 reports 80 Waymo events and a Waymo rate of 0.2948 incidents per million miles. Under the dynamic benchmark, the human rate is 1.6154 IPMM, corresponding to approximately 438.30 expected events over Waymo’s exposure. Under the non-dynamic benchmark, the human rate is 1.4573 IPMM, corresponding to approximately 395.41 expected events.

## Why the number moves

The dynamic and non-dynamic benchmarks are different comparison specifications. The dynamic benchmark is intended to better align the human benchmark with the geographic distribution of Waymo driving. In the supplied CSV3, the estimated reduction moves from 79.77% to 81.75%, a difference of about two percentage points. Both confidence intervals remain well above zero.

## What not to say

- Do not say Waymo prevents 80% of crashes. The dataset compares rates and does not establish causation.
- Do not say every city has the same reduction. This memo reports the all-location aggregate.
- Do not describe the result as a comparison of all crashes. It concerns crashes involving an airbag deployment.
- Do not imply the CSV4 calculation has independently reproduced the official dynamic benchmark. A first-pass geographic aggregation does not yet match CSV3 and is flagged for further reconciliation.

## Data-quality and methodological caveat

The official CSV3 results reproduce the rounded claim. A simple independent aggregation of CSV4's airbag benchmark counts, human vehicle miles and Waymo miles yields 1.5388 IPMM, rather than CSV3's official dynamic benchmark of 1.6154 IPMM. The difference is documented in the accompanying code and dashboard. The exact geographic aggregation and benchmark construction must be reconciled before claiming a full independent reproduction.

Waymo's October 2, 2026 release notes report corrections to an earlier CSV4 release involving repeated Atlanta S2 cells and an incorrect benchmark year. The supplied CSV4 is the corrected `v2` file.

## Bottom line

The supplied official CSV3 supports the qualified statement that Waymo's rider-only vehicles had about 80% fewer crashes involving airbag deployment than the human benchmark across the reported locations and exposure. The finding should be presented as an observational rate comparison, with its benchmark sensitivity and data limitations disclosed.
