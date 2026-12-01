from pathlib import Path
import json
import pandas as pd
import streamlit as st

ROOT = Path(__file__).resolve().parent
SUMMARY = ROOT / 'outputs/analysis_summary.json'

st.set_page_config(page_title='Waymo Safety Claim Verification', page_icon='🚘', layout='wide')
st.title('Waymo Safety Claim Verification')
st.caption('An independent, reproducible review of Waymo’s airbag-deployment crash comparison through June 2026.')

if not SUMMARY.exists():
    st.warning('Run `python src/analyze.py` first to generate the analysis outputs.')
    st.stop()

report = json.loads(SUMMARY.read_text())
dynamic = next(x for x in report['comparisons'] if x['benchmark_method'] == 'Dynamic')
non_dynamic = next(x for x in report['comparisons'] if x['benchmark_method'] == 'Non-dynamic')

c1, c2, c3, c4 = st.columns(4)
c1.metric('Waymo crashes', f"{report['waymo_count']:,}")
c2.metric('Waymo rate', f"{report['waymo_ipmm']:.3f} IPMM")
c3.metric('Dynamic reduction', f"{dynamic['reduction_pct']:.1f}%", f"95% CI {dynamic['ci_low_pct']:.1f}%–{dynamic['ci_high_pct']:.1f}%")
c4.metric('Non-dynamic reduction', f"{non_dynamic['reduction_pct']:.1f}%", f"95% CI {non_dynamic['ci_low_pct']:.1f}%–{non_dynamic['ci_high_pct']:.1f}%")

st.subheader('Benchmark sensitivity')
st.write('The headline reduction remains close to 80% under both benchmark specifications.')
comparison = pd.DataFrame(report['comparisons'])
st.dataframe(comparison[['benchmark_method','Benchmark IPMM','Predicted Benchmark Count','reduction_pct','ci_low_pct','ci_high_pct']], use_container_width=True, hide_index=True)
for image in ['benchmark_sensitivity.png','observed_vs_expected.png']:
    path = ROOT / 'outputs/figures' / image
    if path.exists():
        st.image(str(path), use_container_width=True)

st.subheader('Reproducibility and limitations')
audit = report['csv4_first_pass_audit']
st.warning('CSV4 first-pass reconstruction is not reconciled to the official CSV3 dynamic benchmark. It is shown as a diagnostic check, not as a reproduced official result.')
st.json(audit)
st.markdown('''**Interpretation:** This is an observational comparison of crash rates, not a causal estimate. It does not prove that automation caused the difference. The comparison depends on benchmark construction, exposure alignment, crash definitions, reporting practices and statistical uncertainty.''')
st.markdown('[Waymo Safety Impact Data Hub](https://waymo.com/safety/impact/)')
