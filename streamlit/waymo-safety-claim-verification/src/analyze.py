from pathlib import Path
import json
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
CSV3 = ROOT / 'data/raw/waymo_csv3_collision_comparisons.csv'
CSV4 = ROOT / 'data/raw/waymo_csv4_dynamic_benchmark_v2.csv'
OUT = ROOT / 'outputs'
FIG = OUT / 'figures'
OUT.mkdir(exist_ok=True)
FIG.mkdir(exist_ok=True)


def main():
    d3 = pd.read_csv(CSV3)
    d4 = pd.read_csv(CSV4)
    required3 = {'Outcome','Benchmark Comparison','County Name','Grouping Type','Waymo Count','Waymo IPMM','Benchmark IPMM','Predicted Benchmark Count','Waymo Percent Reduction','Waymo Percent Reduction CI Lower','Waymo Percent Reduction CI Upper'}
    required4 = {'state_name','county_name','S2 Cell','Outcome','Benchmark Crash Count','HPMS Yearly Vehicle Miles Traveled','Waymo RO Miles'}
    if not required3.issubset(d3.columns) or not required4.issubset(d4.columns):
        raise ValueError('Input CSV schema differs from the expected Waymo release schema.')

    target = d3[(d3['Outcome'] == 'Any Airbag Deployment') &
                (d3['County Name'] == 'All Locations (mileage blended)') &
                (d3['Grouping Type'] == 'All Crashes')].copy()
    if len(target) != 2:
        raise ValueError(f'Expected exactly two all-location airbag rows, found {len(target)}.')
    target['reduction_pct'] = -100 * target['Waymo Percent Reduction']
    target['ci_low_pct'] = -100 * target['Waymo Percent Reduction CI Upper']
    target['ci_high_pct'] = -100 * target['Waymo Percent Reduction CI Lower']
    target['benchmark_method'] = target['Benchmark Comparison'].map(
        lambda x: 'Non-dynamic' if 'non-Dynamic' in x else 'Dynamic')
    target = target.sort_values('benchmark_method')

    # A transparent first-pass CSV4 reconstruction. This deliberately remains
    # an audit calculation, not a claim of exact reproduction of Waymo's pipeline.
    air = d4[d4['Outcome'].eq('airbag')].copy()
    air['expected_benchmark_crashes_naive'] = (
        air['Benchmark Crash Count'] / air['HPMS Yearly Vehicle Miles Traveled']
        * air['Waymo RO Miles']
    )
    miles = air['Waymo RO Miles'].sum()
    naive_expected = air['expected_benchmark_crashes_naive'].sum()
    naive_ipmm = naive_expected / miles * 1_000_000 if miles else None
    official_dynamic = float(target.loc[target['benchmark_method'].eq('Dynamic'), 'Benchmark IPMM'].iloc[0])
    gap = naive_ipmm - official_dynamic

    result = {
        'project': 'Waymo Safety Claim Verification',
        'claim': 'Driverless taxis have about 80% fewer crashes where an airbag goes off.',
        'data_period': 'Through June 2026',
        'source': 'Waymo Safety Impact Data Hub, supplied CSV3 and corrected CSV4 v2',
        'waymo_count': int(target['Waymo Count'].iloc[0]),
        'waymo_ipmm': float(target['Waymo IPMM'].iloc[0]),
        'comparisons': target[['benchmark_method','Benchmark IPMM','Predicted Benchmark Count','reduction_pct','ci_low_pct','ci_high_pct']].to_dict(orient='records'),
        'csv4_first_pass_audit': {
            'outcome_filter': 'airbag',
            'waymo_ro_miles_sum': float(miles),
            'naive_expected_benchmark_crashes': float(naive_expected),
            'naive_dynamic_benchmark_ipmm': float(naive_ipmm),
            'official_csv3_dynamic_benchmark_ipmm': official_dynamic,
            'difference_ipmm': float(gap),
            'status': 'Not reconciled; this first-pass aggregation is diagnostic only.'
        }
    }
    (OUT / 'analysis_summary.json').write_text(json.dumps(result, indent=2))
    target.to_csv(OUT / 'benchmark_comparison.csv', index=False)

    # Chart 1: reductions and 95% CIs.
    fig, ax = plt.subplots(figsize=(8, 4.8))
    y = range(len(target))
    vals = target['reduction_pct'].to_numpy()
    lows = target['ci_low_pct'].to_numpy()
    highs = target['ci_high_pct'].to_numpy()
    ax.errorbar(vals, list(y), xerr=[vals-lows, highs-vals], fmt='o', capsize=5)
    ax.set_yticks(list(y), target['benchmark_method'])
    ax.set_xlabel('Fewer airbag-deployment crashes vs. benchmark (%)')
    ax.set_title('Waymo airbag-deployment comparison')
    ax.grid(axis='x', alpha=.25)
    fig.tight_layout()
    fig.savefig(FIG / 'benchmark_sensitivity.png', dpi=180)
    plt.close(fig)

    # Chart 2: observed vs expected event counts under both benchmarks.
    fig, ax = plt.subplots(figsize=(8, 4.8))
    names = target['benchmark_method'].tolist()
    expected = target['Predicted Benchmark Count'].tolist()
    ax.bar(names, expected, label='Expected benchmark crashes')
    ax.axhline(int(target['Waymo Count'].iloc[0]), linestyle='--', label='Waymo observed crashes')
    ax.set_ylabel('Crash count over Waymo exposure')
    ax.set_title('Observed Waymo crashes vs. benchmark expectation')
    ax.legend()
    ax.grid(axis='y', alpha=.2)
    fig.tight_layout()
    fig.savefig(FIG / 'observed_vs_expected.png', dpi=180)
    plt.close(fig)

    print(json.dumps(result, indent=2))

if __name__ == '__main__':
    main()
