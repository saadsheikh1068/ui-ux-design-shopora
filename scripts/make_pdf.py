#!/usr/bin/env python3
"""Build design-handoff.pdf from the handoff summary + exported boards (reportlab)."""
import os
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib.colors import HexColor, white
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image, Table, TableStyle, PageBreak
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT
ROOT=os.path.join(os.path.dirname(__file__),"..")
NAVY=HexColor("#0B1F3A"); GOLD=HexColor("#C9A227"); PLUM=HexColor("#6D1F3C"); INK=HexColor("#22162B"); MUTED=HexColor("#7A6E7E")
S=lambda n,**k: ParagraphStyle(n,**k)
title=S("t",fontName="Times-Bold",fontSize=34,leading=38,textColor=white)
sub=S("s",fontName="Helvetica",fontSize=12,leading=16,textColor=HexColor("#D8CFE0"))
h=S("h",fontName="Helvetica-Bold",fontSize=15,leading=19,textColor=PLUM,spaceBefore=14,spaceAfter=6)
body=S("b",fontName="Helvetica",fontSize=10.5,leading=15,textColor=INK,alignment=TA_LEFT)
small=S("sm",fontName="Helvetica",fontSize=9.5,leading=13,textColor=MUTED)
def cover(canvas,doc):
    if doc.page==1:
        canvas.saveState(); canvas.setFillColor(NAVY); canvas.rect(0,0,A4[0],A4[1],fill=1,stroke=0); canvas.restoreState()
def footer(canvas,doc):
    if doc.page>1:
        canvas.saveState(); canvas.setFont("Helvetica",8); canvas.setFillColor(MUTED)
        canvas.drawString(15*mm,12*mm,"Shopora concept design - Saad Solutions - guru.com/freelancers/saad-solutions")
        canvas.drawRightString(A4[0]-15*mm,12*mm,str(doc.page)); canvas.restoreState()
story=[Spacer(1,55*mm),Paragraph("SAAD SOLUTIONS - SAMPLE / CONCEPT PROJECT",S("e",fontName="Helvetica-Bold",fontSize=10,textColor=GOLD)),
Spacer(1,6*mm),Paragraph("Shopora",title),Spacer(1,3*mm),
Paragraph("Fashion E-Commerce UI/UX Design - Design Handoff",S("t2",fontName="Times-Bold",fontSize=17,leading=21,textColor=white)),
Spacer(1,8*mm),Paragraph("Mobile app screens + responsive web homepage, design system, user flows and developer handoff notes. Fictional brand; all products, prices and orders are demo data.",sub),
Spacer(1,10*mm),Paragraph("Guru service: UI UX Design for Websites &amp; Mobile Apps",S("g",fontName="Helvetica-Bold",fontSize=11,textColor=GOLD)),PageBreak()]
story+= [Paragraph("About this concept",h),
Paragraph("Shopora is a fictional fashion e-commerce brand designed as a portfolio sample. It demonstrates a complete shopping journey across mobile and web, built on one documented design system. All visuals are original shapes, gradients and copy - no stock photography or third-party logos.",body),
Paragraph("<b>Honest delivery note:</b> this concept is delivered as an interactive HTML prototype plus exported screen boards. No editable Figma file exists for this sample; one can be produced on request for a real project.",body),
Paragraph("Screens",h)]
rows=[[Paragraph("<b>#</b>",body),Paragraph("<b>Screen</b>",body),Paragraph("<b>Key elements</b>",body)]]
for r in [("01","Mobile Home","Search, category chips, seasonal hero, trending grid, tab bar"),
("02","Mobile Product Listing","Filters, 2-column product cards, add to bag"),
("03","Mobile Product Detail","Gallery, size/colour selectors, reviews, save / add to bag"),
("04","Mobile Cart / Checkout","Steps, quantity steppers, promo, totals, primary CTA"),
("05","Mobile Profile","Member stats, order status cards, account menu"),
("06","Web Homepage","Top nav, hero, trust row, trending grid")]:
    rows.append([Paragraph(c,body) for c in r])
t=Table(rows,colWidths=[12*mm,48*mm,115*mm]); t.setStyle(TableStyle([("BACKGROUND",(0,0),(-1,0),HexColor("#F3E2D8")),("GRID",(0,0),(-1,-1),.5,HexColor("#EADFD8")),("VALIGN",(0,0),(-1,-1),"TOP"),("TOPPADDING",(0,0),(-1,-1),5),("BOTTOMPADDING",(0,0),(-1,-1),5)]))
story+=[t,Paragraph("Design tokens",h),
Paragraph("<b>Colours:</b> Plum Primary #6D1F3C - Plum Light #8A2A4E - Gold Accent #C9A227 - Ink #22162B - Ivory Background #FBF7F2 - Blush #F3E2D8 - Sage #9DB29A - Muted Text #7A6E7E - Border #EADFD8.",body),
Paragraph("<b>Typography:</b> serif display 34-58px for headlines; sans-serif bold 20-28px headings; 16-17px body; 13-14px captions.",body),
Paragraph("<b>Spacing &amp; shape:</b> 4pt scale (4/8/12/16/24/32/48); radius inputs 12, buttons 14, cards 16-18, hero 22-28.",body),
Paragraph("Components",h),
Paragraph("Primary/secondary/small/full-width buttons (min height 44px), filter and size chips with clear selected states, search and promo inputs, product cards, order cards with status tags, colour swatches, and a mobile tab bar (Home, Shop, Saved, Profile).",body),
Paragraph("Responsive behaviour",h),
Paragraph("Mobile (up to 820px): single column, 2-column product grid, bottom tab bar. Web: two-column hero, 4-column grid, top navigation. Fluid grids and fixed image aspect ratios prevent layout shift; no horizontal scrolling.",body),
Paragraph("Interaction &amp; accessibility",h),
Paragraph("Single-select chips, add-to-bag confirmation with a live-region toast, quantity steppers clamped 1-9, checkout step indicator, guest checkout by design. Plum on ivory and white on plum meet WCAG AA for UI/large text; gold focus-visible outlines; aria-labels on icon controls; selected states never rely on colour alone; tap targets at least 44px.",body),
Paragraph("Developer handoff",h),
Paragraph("Tokens map 1:1 to CSS custom properties in prototype/style.css. Build order: tokens, buttons/chips/inputs, product card, navigation, screens. Replace concept gradient imagery with real photography at the same aspect ratios. States still to design for production: empty cart, out-of-stock size, form errors, loading skeletons, order-tracking detail.",body),
Paragraph("User flow",h),
Paragraph("Shopping: Browse -&gt; Product -&gt; Cart -&gt; Checkout -&gt; Confirmation. Account: Sign in -&gt; Profile -&gt; Orders / Wishlist / Settings.",body)]
for img,cap in [("mobile-screens.png","Mobile app screens"),("web-screen.png","Web homepage"),("style-guide.png","Style guide & design system"),("user-flow.png","User flow")]:
    story+=[PageBreak(),Paragraph(cap,h),Image(os.path.join(ROOT,"images",img),width=175*mm,height=175*mm*0.62,kind="proportional"),
    Paragraph("Shopora concept - fictional brand, demo data. Designed by Saad Solutions.",small)]
SimpleDocTemplate(os.path.join(ROOT,"design-handoff.pdf"),pagesize=A4,leftMargin=15*mm,rightMargin=15*mm,topMargin=15*mm,bottomMargin=15*mm,
title="Shopora UI/UX Design Handoff - Saad Solutions",author="Saad Solutions").build(story,onFirstPage=cover,onLaterPages=footer)
print("PDF written")
