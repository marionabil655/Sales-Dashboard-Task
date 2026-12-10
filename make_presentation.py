"""Builds Sales-Dashboard-Presentation.pptx from the charts."""
import pandas as pd
from pptx import Presentation
from pptx.util import Inches, Pt

df = pd.read_csv("sales_data.csv")
p = Presentation(); p.slide_width, p.slide_height = Inches(13.33), Inches(7.5)

def slide(title, lines=(), img=None):
    s = p.slides.add_slide(p.slide_layouts[5])
    s.shapes.title.text = title
    if lines:
        tb = s.shapes.add_textbox(Inches(.8), Inches(1.8), Inches(11.5), Inches(5)).text_frame
        for i, t in enumerate(lines):
            para = tb.paragraphs[0] if i == 0 else tb.add_paragraph()
            para.text = t; para.font.size = Pt(24)
    if img:
        s.shapes.add_picture(img, Inches(3.2), Inches(1.6), height=Inches(5.6))

slide("Coffee Shop Sales Dashboard", ["Name: Mario Nabil", "ID: 512395929",
      "Tasks: Data Visualization + Git & GitHub"])
slide("Dataset", [f"{len(df)} orders during 2025", "Columns: " + ", ".join(df.columns),
      f"Total revenue: {df.Total.sum():,} EGP", f"Average order: {df.Total.mean():.1f} EGP"])
slide("Power BI Dashboard", img="charts/powerbi_dashboard.jpg")
for name, t in [("revenue_by_month", "Revenue by Month"), ("revenue_by_product", "Revenue by Product"),
                ("revenue_by_city", "Revenue Share by City"), ("payment_methods", "Orders by Payment Method")]:
    slide(t, img=f"charts/{name}.png")
slide("Git & GitHub Commands", ["git init", "git add .", 'git commit -m "Add sales dataset, analysis script and charts"',
      "git branch -M main", "git remote add origin <repo-url>", "git push -u origin main"])
p.save("Sales-Dashboard-Presentation.pptx"); print("saved", len(p.slides.__iter__.__self__._sldIdLst), "slides")
