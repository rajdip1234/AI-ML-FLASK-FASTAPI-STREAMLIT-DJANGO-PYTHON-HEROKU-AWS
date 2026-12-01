from pathlib import Path
import json
from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image, KeepTogether

ROOT=Path(__file__).resolve().parent
D=json.loads((ROOT/'outputs/analysis_summary.json').read_text())
dyn=next(x for x in D['comparisons'] if x['benchmark_method']=='Dynamic')
non=next(x for x in D['comparisons'] if x['benchmark_method']=='Non-dynamic')
styles=getSampleStyleSheet()
styles.add(ParagraphStyle(name='Kicker', parent=styles['Normal'], fontSize=8, leading=10, textColor=colors.HexColor('#344054'), spaceAfter=6))
styles.add(ParagraphStyle(name='MemoTitle', parent=styles['Title'], fontName='Helvetica-Bold', fontSize=19, leading=23, alignment=TA_LEFT, textColor=colors.HexColor('#101828'), spaceAfter=10))
styles.add(ParagraphStyle(name='SectionX', parent=styles['Heading2'], fontSize=10, leading=13, textColor=colors.HexColor('#101828'), spaceBefore=9, spaceAfter=4))
styles.add(ParagraphStyle(name='BodyX', parent=styles['BodyText'], fontSize=9, leading=13, spaceAfter=5))
styles.add(ParagraphStyle(name='SmallX', parent=styles['BodyText'], fontSize=7.2, leading=10, textColor=colors.HexColor('#475467')))
path=ROOT/'docs/claim_verification_memo.pdf'
doc=SimpleDocTemplate(str(path), pagesize=letter, rightMargin=.62*inch,leftMargin=.62*inch,topMargin=.55*inch,bottomMargin=.55*inch)
story=[]
story.append(Paragraph('CITY DEPARTMENT OF TRANSPORTATION · POLICY ANALYSIS',styles['Kicker']))
story.append(Paragraph('Waymo’s airbag-crash claim holds up overall',styles['MemoTitle']))
meta=[[Paragraph('<b>To</b>',styles['BodyX']), 'Council Member'],[Paragraph('<b>From</b>',styles['BodyX']), 'Transportation Analyst'],[Paragraph('<b>Re</b>',styles['BodyX']), '“Driverless taxis have about 80% fewer crashes where an airbag goes off”']]
t=Table(meta,colWidths=[.48*inch,6.25*inch]);t.setStyle(TableStyle([('VALIGN',(0,0),(-1,-1),'TOP'),('LINEBELOW',(0,-1),(-1,-1),.5,colors.HexColor('#D0D5DD')),('BOTTOMPADDING',(0,0),(-1,-1),4)]));story += [t,Spacer(1,9)]
story.append(Paragraph('RECOMMENDED WORDING',styles['SectionX']))
quote=Table([[Paragraph('“In Waymo’s published collision comparison, its rider-only vehicles had about 82% fewer crashes involving an airbag deployment than the human-driver benchmark, over the same reported operating exposure.”',styles['BodyX'])]],colWidths=[6.72*inch])
quote.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,-1),colors.HexColor('#FFF4CC')),('LINEBEFORE',(0,0),(0,-1),3,colors.HexColor('#D99A00')),('LEFTPADDING',(0,0),(-1,-1),10),('RIGHTPADDING',(0,0),(-1,-1),10),('TOPPADDING',(0,0),(-1,-1),8),('BOTTOMPADDING',(0,0),(-1,-1),6)]));story.append(quote)
story.append(Paragraph(f"Dynamic benchmark: {dyn['reduction_pct']:.2f}% fewer (95% CI {dyn['ci_low_pct']:.2f}%–{dyn['ci_high_pct']:.2f}%). Non-dynamic benchmark: {non['reduction_pct']:.2f}% fewer (95% CI {non['ci_low_pct']:.2f}%–{non['ci_high_pct']:.2f}%).",styles['SmallX']))
story.append(Paragraph('WHAT THE DATA SHOW',styles['SectionX']))
story.append(Paragraph(f"The supplied CSV3 reports {D['waymo_count']} Waymo airbag-deployment crashes and a Waymo rate of {D['waymo_ipmm']:.4f} incidents per million miles (IPMM). Under the dynamic benchmark, the human rate is {dyn['Benchmark IPMM']:.4f} IPMM, corresponding to {dyn['Predicted Benchmark Count']:.1f} expected crashes over Waymo’s reported exposure. Under the non-dynamic benchmark, the human rate is {non['Benchmark IPMM']:.4f} IPMM, corresponding to {non['Predicted Benchmark Count']:.1f} expected crashes.",styles['BodyX']))
story.append(Paragraph('BENCHMARK SENSITIVITY',styles['SectionX']))
data=[['Benchmark','Human rate (IPMM)','Expected crashes','Reduction','95% interval'],['Dynamic',f"{dyn['Benchmark IPMM']:.3f}",f"{dyn['Predicted Benchmark Count']:.1f}",f"{dyn['reduction_pct']:.1f}%",f"{dyn['ci_low_pct']:.1f}–{dyn['ci_high_pct']:.1f}%"],['Non-dynamic',f"{non['Benchmark IPMM']:.3f}",f"{non['Predicted Benchmark Count']:.1f}",f"{non['reduction_pct']:.1f}%",f"{non['ci_low_pct']:.1f}–{non['ci_high_pct']:.1f}%"]]
t=Table(data,colWidths=[1.05*inch,1.25*inch,1.2*inch,1.0*inch,1.35*inch]);t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),colors.HexColor('#F2F4F7')),('TEXTCOLOR',(0,0),(-1,0),colors.HexColor('#344054')),('FONTNAME',(0,0),(-1,0),'Helvetica-Bold'),('FONTSIZE',(0,0),(-1,-1),7.5),('GRID',(0,0),(-1,-1),.35,colors.HexColor('#D0D5DD')),('ALIGN',(1,1),(-1,-1),'RIGHT'),('TOPPADDING',(0,0),(-1,-1),5),('BOTTOMPADDING',(0,0),(-1,-1),5)]));story.append(t)
story.append(Paragraph('WHY THE NUMBER MOVES',styles['SectionX']))
story.append(Paragraph(f"The dynamic benchmark is designed to better align the human benchmark with the geographic distribution of Waymo driving. In the supplied CSV3, this changes the estimated reduction by about {abs(dyn['reduction_pct']-non['reduction_pct']):.1f} percentage points. Both confidence intervals remain above zero. The result is therefore robust to this benchmark choice in the supplied aggregate data.",styles['BodyX']))
story.append(Paragraph('WHAT NOT TO SAY',styles['SectionX']))
story.append(Paragraph('• Do not say Waymo prevents 80% of crashes. This is an observational rate comparison, not a causal estimate.<br/>• Do not imply every city has the same reduction. This memo reports the all-location aggregate.<br/>• Do not describe this as all crashes. The outcome is crashes involving airbag deployment in any vehicle.',styles['BodyX']))
story.append(Paragraph('DATA-QUALITY NOTE',styles['SectionX']))
story.append(Paragraph('A first-pass independent aggregation of the supplied CSV4 geographic data produces 1.5388 IPMM, not the official CSV3 dynamic benchmark of 1.6154 IPMM. The gap is documented in the project code and dashboard. The first-pass calculation is diagnostic only and is not presented as an exact reproduction. Waymo’s October 2, 2026 release notes also describe corrections to an earlier CSV4 release affecting repeated Atlanta S2 cells and the benchmark year; the supplied file is the corrected v2.',styles['BodyX']))
story.append(Paragraph('BOTTOM LINE',styles['SectionX']))
story.append(Paragraph('The supplied official CSV3 supports the qualified statement that Waymo’s rider-only vehicles had about 80% fewer crashes involving airbag deployment than the human benchmark across the reported locations and exposure. Present it as an observational comparison and disclose the benchmark sensitivity and unresolved CSV4 reconciliation.',styles['BodyX']))
story.append(Spacer(1,5))
story.append(Paragraph('Sources: Waymo Safety Impact Data Hub (through June 2026); Waymo Safety Impact Data Hub Release Notes, October 2, 2026. https://waymo.com/safety/impact/',styles['SmallX']))
doc.build(story)
print(path)
