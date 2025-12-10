"""
Sweet Delights Bakery: Holiday Cupcake Analysis
PowerPoint Presentation Generator

Run: python create_presentation.py
Requires: pip install python-pptx
"""

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RgbColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.oxml.ns import nsmap
from pptx.oxml import parse_xml

# Create presentation with widescreen dimensions
prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)

# Color scheme
DARK_BLUE = RgbColor(0, 51, 102)
LIGHT_BLUE = RgbColor(0, 112, 192)
ORANGE = RgbColor(237, 125, 49)
GREEN = RgbColor(84, 130, 53)
RED = RgbColor(192, 0, 0)
GRAY = RgbColor(128, 128, 128)
WHITE = RgbColor(255, 255, 255)
LIGHT_GRAY = RgbColor(242, 242, 242)


def add_title_slide(prs, title, subtitle):
    """Add a title slide"""
    slide_layout = prs.slide_layouts[6]  # Blank
    slide = prs.slides.add_slide(slide_layout)

    # Background shape
    shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, prs.slide_height)
    shape.fill.solid()
    shape.fill.fore_color.rgb = DARK_BLUE
    shape.line.fill.background()

    # Title
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(2.5), Inches(12.333), Inches(1.5))
    tf = title_box.text_frame
    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(44)
    p.font.bold = True
    p.font.color.rgb = WHITE
    p.alignment = PP_ALIGN.CENTER

    # Subtitle
    sub_box = slide.shapes.add_textbox(Inches(0.5), Inches(4.2), Inches(12.333), Inches(1))
    tf = sub_box.text_frame
    p = tf.paragraphs[0]
    p.text = subtitle
    p.font.size = Pt(24)
    p.font.color.rgb = RgbColor(200, 200, 200)
    p.alignment = PP_ALIGN.CENTER

    return slide


def add_section_slide(prs, title):
    """Add a section divider slide"""
    slide_layout = prs.slide_layouts[6]  # Blank
    slide = prs.slides.add_slide(slide_layout)

    # Left accent bar
    shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(0.3), prs.slide_height)
    shape.fill.solid()
    shape.fill.fore_color.rgb = ORANGE
    shape.line.fill.background()

    # Title
    title_box = slide.shapes.add_textbox(Inches(0.8), Inches(3), Inches(12), Inches(1.5))
    tf = title_box.text_frame
    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(40)
    p.font.bold = True
    p.font.color.rgb = DARK_BLUE

    return slide


def add_content_slide(prs, title, content_func):
    """Add a content slide with custom content function"""
    slide_layout = prs.slide_layouts[6]  # Blank
    slide = prs.slides.add_slide(slide_layout)

    # Header bar
    header = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, Inches(1.1))
    header.fill.solid()
    header.fill.fore_color.rgb = DARK_BLUE
    header.line.fill.background()

    # Title
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.25), Inches(12), Inches(0.7))
    tf = title_box.text_frame
    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(28)
    p.font.bold = True
    p.font.color.rgb = WHITE

    # Call content function to add specific content
    content_func(slide)

    return slide


def add_metric_box(slide, left, top, width, height, label, value, color):
    """Add a metric box with label and value"""
    # Box
    box = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
    box.fill.solid()
    box.fill.fore_color.rgb = color
    box.line.fill.background()

    # Value
    val_box = slide.shapes.add_textbox(left, top + Inches(0.2), width, Inches(0.8))
    tf = val_box.text_frame
    p = tf.paragraphs[0]
    p.text = value
    p.font.size = Pt(36)
    p.font.bold = True
    p.font.color.rgb = WHITE
    p.alignment = PP_ALIGN.CENTER

    # Label
    lbl_box = slide.shapes.add_textbox(left, top + Inches(0.9), width, Inches(0.5))
    tf = lbl_box.text_frame
    p = tf.paragraphs[0]
    p.text = label
    p.font.size = Pt(14)
    p.font.color.rgb = WHITE
    p.alignment = PP_ALIGN.CENTER


def add_table(slide, left, top, width, height, data, col_widths=None):
    """Add a table to the slide"""
    rows = len(data)
    cols = len(data[0])
    table = slide.shapes.add_table(rows, cols, left, top, width, height).table

    if col_widths:
        for i, w in enumerate(col_widths):
            table.columns[i].width = w

    for i, row_data in enumerate(data):
        for j, cell_data in enumerate(row_data):
            cell = table.cell(i, j)
            cell.text = str(cell_data)
            para = cell.text_frame.paragraphs[0]
            para.font.size = Pt(12)
            para.alignment = PP_ALIGN.CENTER

            if i == 0:  # Header row
                para.font.bold = True
                para.font.color.rgb = WHITE
                cell.fill.solid()
                cell.fill.fore_color.rgb = DARK_BLUE
            else:
                cell.fill.solid()
                cell.fill.fore_color.rgb = LIGHT_GRAY if i % 2 == 0 else WHITE

    return table


# =============================================================================
# SLIDE CONTENT FUNCTIONS
# =============================================================================

def executive_summary_content(slide):
    """Executive Summary slide content"""
    # Key metrics boxes
    add_metric_box(slide, Inches(1), Inches(1.5), Inches(3.5), Inches(1.5),
                   "OPTIMAL QUANTITY", "331", DARK_BLUE)
    add_metric_box(slide, Inches(5), Inches(1.5), Inches(3.5), Inches(1.5),
                   "EXPECTED PROFIT", "$809/day", GREEN)
    add_metric_box(slide, Inches(9), Inches(1.5), Inches(3.5), Inches(1.5),
                   "SERVICE LEVEL", "72.7%", LIGHT_BLUE)

    # Summary text
    text_box = slide.shapes.add_textbox(Inches(0.5), Inches(3.3), Inches(12.333), Inches(1))
    tf = text_box.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "Sweet Delights should prepare 331 cupcakes daily during the holiday season to maximize expected profit."
    p.font.size = Pt(18)
    p.alignment = PP_ALIGN.CENTER

    # Daily breakdown table
    data = [
        ["Outcome", "Expected Value", "% of Production"],
        ["Sold", "292 cupcakes", "88%"],
        ["Donated", "39 cupcakes", "12%"],
        ["Unmet Demand", "8 cupcakes", "—"],
    ]
    add_table(slide, Inches(3), Inches(4.3), Inches(7), Inches(1.8), data)

    # Bottom insight
    insight_box = slide.shapes.add_textbox(Inches(0.5), Inches(6.4), Inches(12.333), Inches(0.8))
    tf = insight_box.text_frame
    p = tf.paragraphs[0]
    p.text = "Key Insight: Understocking costs 2.67× more than overstocking, driving inventory above mean demand"
    p.font.size = Pt(14)
    p.font.italic = True
    p.font.color.rgb = GRAY
    p.alignment = PP_ALIGN.CENTER


def parameters_content(slide):
    """Problem Parameters slide content"""
    # Financial parameters
    fin_label = slide.shapes.add_textbox(Inches(0.5), Inches(1.3), Inches(6), Inches(0.5))
    tf = fin_label.text_frame
    p = tf.paragraphs[0]
    p.text = "FINANCIAL PARAMETERS"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = DARK_BLUE

    fin_data = [
        ["Parameter", "Symbol", "Value"],
        ["Selling Price", "p", "$5.00"],
        ["Production Cost", "c", "$2.00"],
        ["Salvage Value", "s", "$0.50"],
        ["Shortage Penalty", "g", "$1.00"],
    ]
    add_table(slide, Inches(0.5), Inches(1.8), Inches(5.5), Inches(2.2), fin_data)

    # Demand parameters
    dem_label = slide.shapes.add_textbox(Inches(7), Inches(1.3), Inches(6), Inches(0.5))
    tf = dem_label.text_frame
    p = tf.paragraphs[0]
    p.text = "DEMAND PARAMETERS"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = DARK_BLUE

    dem_data = [
        ["Parameter", "Symbol", "Value"],
        ["Mean Demand", "μ", "300"],
        ["Std. Deviation", "σ", "50"],
        ["Distribution", "—", "Normal"],
    ]
    add_table(slide, Inches(7), Inches(1.8), Inches(5.5), Inches(1.8), dem_data)

    # Unit economics box
    econ_box = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(2), Inches(4.5), Inches(9), Inches(1))
    econ_box.fill.solid()
    econ_box.fill.fore_color.rgb = LIGHT_GRAY
    econ_box.line.color.rgb = DARK_BLUE

    econ_text = slide.shapes.add_textbox(Inches(2), Inches(4.7), Inches(9), Inches(0.6))
    tf = econ_text.text_frame
    p = tf.paragraphs[0]
    p.text = "Unit Economics: Revenue $5 - Cost $2 = Margin $3 per cupcake"
    p.font.size = Pt(20)
    p.font.bold = True
    p.alignment = PP_ALIGN.CENTER

    # Goodwill explanation
    gw_box = slide.shapes.add_textbox(Inches(0.5), Inches(5.8), Inches(12), Inches(1.2))
    tf = gw_box.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "Goodwill Effects:\n• Donation benefit ($0.50): Reduces overstocking cost by providing salvage value\n• Shortage penalty ($1.00): Increases understocking cost due to customer dissatisfaction"
    p.font.size = Pt(14)


def cost_structure_content(slide):
    """Cost Structure Analysis slide content"""
    # Understocking cost
    under_label = slide.shapes.add_textbox(Inches(0.5), Inches(1.3), Inches(6), Inches(0.4))
    tf = under_label.text_frame
    p = tf.paragraphs[0]
    p.text = "UNDERSTOCKING COST (Cu)"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = RED

    # Cu bar
    cu_bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.5), Inches(1.8), Inches(8), Inches(0.6))
    cu_bar.fill.solid()
    cu_bar.fill.fore_color.rgb = RED
    cu_bar.line.fill.background()

    cu_text = slide.shapes.add_textbox(Inches(0.7), Inches(1.85), Inches(7.5), Inches(0.5))
    tf = cu_text.text_frame
    p = tf.paragraphs[0]
    p.text = "$4.00 = Lost Margin ($3.00) + Goodwill Loss ($1.00)"
    p.font.size = Pt(14)
    p.font.color.rgb = WHITE
    p.font.bold = True

    # Overstocking cost
    over_label = slide.shapes.add_textbox(Inches(0.5), Inches(2.7), Inches(6), Inches(0.4))
    tf = over_label.text_frame
    p = tf.paragraphs[0]
    p.text = "OVERSTOCKING COST (Co)"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = LIGHT_BLUE

    # Co bar
    co_bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.5), Inches(3.2), Inches(3), Inches(0.6))
    co_bar.fill.solid()
    co_bar.fill.fore_color.rgb = LIGHT_BLUE
    co_bar.line.fill.background()

    co_text = slide.shapes.add_textbox(Inches(0.7), Inches(3.25), Inches(2.8), Inches(0.5))
    tf = co_text.text_frame
    p = tf.paragraphs[0]
    p.text = "$1.50 = Cost ($2) - Salvage ($0.50)"
    p.font.size = Pt(12)
    p.font.color.rgb = WHITE
    p.font.bold = True

    # Cost ratio insight box
    ratio_box = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.5), Inches(4.2), Inches(12), Inches(1.2))
    ratio_box.fill.solid()
    ratio_box.fill.fore_color.rgb = LIGHT_GRAY
    ratio_box.line.color.rgb = ORANGE
    ratio_box.line.width = Pt(3)

    ratio_text = slide.shapes.add_textbox(Inches(0.7), Inches(4.4), Inches(11.5), Inches(1))
    tf = ratio_text.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "COST RATIO:  Cu : Co  =  $4.00 : $1.50  =  2.67 : 1"
    p.font.size = Pt(24)
    p.font.bold = True
    p.alignment = PP_ALIGN.CENTER

    # Implications
    impl_box = slide.shapes.add_textbox(Inches(0.5), Inches(5.6), Inches(12), Inches(1.5))
    tf = impl_box.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "Implications:\n• Understocking is 2.67× more costly than overstocking\n• This asymmetry drives optimal inventory ABOVE mean demand\n• Better to have leftovers (donate) than to run out (lose customers)"
    p.font.size = Pt(16)


def optimal_quantity_content(slide):
    """Optimal Quantity Calculation slide content"""
    # Formula box
    formula_box = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.5), Inches(1.3), Inches(12), Inches(1.5))
    formula_box.fill.solid()
    formula_box.fill.fore_color.rgb = LIGHT_GRAY

    formula_text = slide.shapes.add_textbox(Inches(0.7), Inches(1.4), Inches(11.5), Inches(1.3))
    tf = formula_text.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "Critical Ratio:  CR = Cu / (Cu + Co) = $4.00 / $5.50 = 0.7273"
    p.font.size = Pt(18)
    p.font.bold = True
    p.alignment = PP_ALIGN.CENTER

    p2 = tf.add_paragraph()
    p2.text = "z-score:  z = Φ⁻¹(0.7273) = 0.6045"
    p2.font.size = Pt(18)
    p2.alignment = PP_ALIGN.CENTER

    p3 = tf.add_paragraph()
    p3.text = "Optimal Quantity:  Q* = μ + z × σ = 300 + (0.6045 × 50) = 331 cupcakes"
    p3.font.size = Pt(18)
    p3.alignment = PP_ALIGN.CENTER

    # Result box
    result_box = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(4), Inches(3.2), Inches(5), Inches(1.2))
    result_box.fill.solid()
    result_box.fill.fore_color.rgb = GREEN

    result_text = slide.shapes.add_textbox(Inches(4), Inches(3.4), Inches(5), Inches(1))
    tf = result_text.text_frame
    p = tf.paragraphs[0]
    p.text = "Q* = 331 cupcakes"
    p.font.size = Pt(32)
    p.font.bold = True
    p.font.color.rgb = WHITE
    p.alignment = PP_ALIGN.CENTER

    # Expected outcomes table
    data = [
        ["Metric", "Value", "Meaning"],
        ["Service Level", "72.7%", "Probability of meeting all demand"],
        ["Expected Sales", "292", "Average cupcakes sold per day"],
        ["Expected Leftovers", "39", "Average donated per day"],
        ["Expected Shortage", "8", "Average unmet demand per day"],
        ["Expected Profit", "$809", "Average daily profit"],
    ]
    add_table(slide, Inches(1.5), Inches(4.7), Inches(10), Inches(2.5), data)


def goodwill_impact_content(slide):
    """Goodwill Impact slide content"""
    # Without goodwill box
    wo_box = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.5), Inches(1.3), Inches(5.8), Inches(2.5))
    wo_box.fill.solid()
    wo_box.fill.fore_color.rgb = LIGHT_GRAY
    wo_box.line.color.rgb = GRAY

    wo_title = slide.shapes.add_textbox(Inches(0.7), Inches(1.4), Inches(5.4), Inches(0.5))
    tf = wo_title.text_frame
    p = tf.paragraphs[0]
    p.text = "WITHOUT Goodwill Effects"
    p.font.size = Pt(18)
    p.font.bold = True
    p.font.color.rgb = GRAY

    wo_content = slide.shapes.add_textbox(Inches(0.7), Inches(1.9), Inches(5.4), Inches(1.8))
    tf = wo_content.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "Cu = $3.00 (margin only)\nCo = $2.00 (full loss)\nCR = 0.600\nQ* = 313 cupcakes"
    p.font.size = Pt(16)
    p.line_spacing = 1.5

    # With goodwill box
    w_box = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(7), Inches(1.3), Inches(5.8), Inches(2.5))
    w_box.fill.solid()
    w_box.fill.fore_color.rgb = GREEN

    w_title = slide.shapes.add_textbox(Inches(7.2), Inches(1.4), Inches(5.4), Inches(0.5))
    tf = w_title.text_frame
    p = tf.paragraphs[0]
    p.text = "WITH Goodwill Effects"
    p.font.size = Pt(18)
    p.font.bold = True
    p.font.color.rgb = WHITE

    w_content = slide.shapes.add_textbox(Inches(7.2), Inches(1.9), Inches(5.4), Inches(1.8))
    tf = w_content.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "Cu = $4.00 (+$1 penalty)\nCo = $1.50 (-$0.50 salvage)\nCR = 0.727\nQ* = 331 cupcakes"
    p.font.size = Pt(16)
    p.font.color.rgb = WHITE
    p.line_spacing = 1.5

    # Arrow and delta
    arrow_box = slide.shapes.add_textbox(Inches(4), Inches(4.2), Inches(5), Inches(0.8))
    tf = arrow_box.text_frame
    p = tf.paragraphs[0]
    p.text = "313 ──────────────────▶ 331"
    p.font.size = Pt(24)
    p.font.bold = True
    p.alignment = PP_ALIGN.CENTER

    delta_box = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(5), Inches(5), Inches(3), Inches(0.8))
    delta_box.fill.solid()
    delta_box.fill.fore_color.rgb = ORANGE

    delta_text = slide.shapes.add_textbox(Inches(5), Inches(5.1), Inches(3), Inches(0.6))
    tf = delta_text.text_frame
    p = tf.paragraphs[0]
    p.text = "+18 cupcakes (+5.8%)"
    p.font.size = Pt(18)
    p.font.bold = True
    p.font.color.rgb = WHITE
    p.alignment = PP_ALIGN.CENTER

    # Insight
    insight = slide.shapes.add_textbox(Inches(0.5), Inches(6.2), Inches(12), Inches(0.8))
    tf = insight.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "Insight: Goodwill effects push optimal quantity UP — shortage penalty increases cost of stockouts, donation benefit reduces cost of excess"
    p.font.size = Pt(14)
    p.font.italic = True
    p.font.color.rgb = GRAY


def risk_analysis_content(slide):
    """Risk Analysis slide content"""
    # Understocking risk
    under_title = slide.shapes.add_textbox(Inches(0.5), Inches(1.3), Inches(6), Inches(0.4))
    tf = under_title.text_frame
    p = tf.paragraphs[0]
    p.text = "UNDERSTOCKING RISK (27% probability)"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = RED

    under_data = [
        ["Impact", "Severity"],
        ["$4.00 lost per cupcake", "HIGH"],
        ["Customer dissatisfaction", "HIGH"],
        ["Reputation damage", "MEDIUM"],
        ["Lost acquisition opportunity", "MEDIUM"],
    ]
    add_table(slide, Inches(0.5), Inches(1.8), Inches(5.5), Inches(2), under_data)

    # Overstocking risk
    over_title = slide.shapes.add_textbox(Inches(7), Inches(1.3), Inches(6), Inches(0.4))
    tf = over_title.text_frame
    p = tf.paragraphs[0]
    p.text = "OVERSTOCKING RISK (73% probability)"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = LIGHT_BLUE

    over_data = [
        ["Impact", "Severity"],
        ["$1.50 lost per cupcake", "MEDIUM"],
        ["Wasted labor/capacity", "LOW"],
        ["Capital tied up", "LOW"],
        ["Mitigated by donations", "—"],
    ]
    add_table(slide, Inches(7), Inches(1.8), Inches(5.5), Inches(2), over_data)

    # Scenario examples
    scenario_box = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.5), Inches(4.2), Inches(12), Inches(2.5))
    scenario_box.fill.solid()
    scenario_box.fill.fore_color.rgb = LIGHT_GRAY

    scenario_title = slide.shapes.add_textbox(Inches(0.7), Inches(4.3), Inches(11.5), Inches(0.5))
    tf = scenario_title.text_frame
    p = tf.paragraphs[0]
    p.text = "SCENARIO ANALYSIS"
    p.font.size = Pt(16)
    p.font.bold = True

    scenario_text = slide.shapes.add_textbox(Inches(0.7), Inches(4.8), Inches(5.5), Inches(1.8))
    tf = scenario_text.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "High-Demand Day (D=350):\n• Shortage: 19 cupcakes\n• Lost profit: $57\n• Goodwill penalty: $19\n• Total cost: $76"
    p.font.size = Pt(14)

    scenario_text2 = slide.shapes.add_textbox(Inches(6.8), Inches(4.8), Inches(5.5), Inches(1.8))
    tf = scenario_text2.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "Low-Demand Day (D=250):\n• Excess: 81 cupcakes\n• Production cost: $162\n• Salvage recovery: -$40.50\n• Net cost: $121.50"
    p.font.size = Pt(14)


def mitigation_content(slide):
    """Risk Mitigation Strategies slide content"""
    data = [
        ["Strategy", "Mechanism", "Impact", "Effort"],
        ["1. Pre-Orders", "Convert uncertain demand to confirmed orders", "HIGH", "LOW"],
        ["2. Dynamic Batching", "Bake in 2 batches based on morning sales", "MEDIUM", "MEDIUM"],
        ["3. Demand Monitoring", "Track weather, events, social trends", "MEDIUM", "MEDIUM"],
        ["4. Product Flexibility", "Repurpose unsold (cake pops, trifles)", "MEDIUM", "LOW"],
        ["5. Corporate Partners", "Standing orders with local businesses", "MEDIUM", "HIGH"],
    ]
    add_table(slide, Inches(0.5), Inches(1.4), Inches(12), Inches(2.8), data)

    # Pre-order spotlight
    spotlight = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.5), Inches(4.5), Inches(12), Inches(2.5))
    spotlight.fill.solid()
    spotlight.fill.fore_color.rgb = LIGHT_GRAY
    spotlight.line.color.rgb = GREEN
    spotlight.line.width = Pt(3)

    spot_title = slide.shapes.add_textbox(Inches(0.7), Inches(4.6), Inches(11.5), Inches(0.5))
    tf = spot_title.text_frame
    p = tf.paragraphs[0]
    p.text = "QUICK WIN: Pre-Order System"
    p.font.size = Pt(18)
    p.font.bold = True
    p.font.color.rgb = GREEN

    spot_content = slide.shapes.add_textbox(Inches(0.7), Inches(5.1), Inches(11.5), Inches(1.7))
    tf = spot_content.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "• Offer 5-10% discount for advance orders\n• Target: 20% of daily volume (60 cupcakes) as pre-orders\n• Effect: Reduces σ from 50 to ~40, narrowing uncertainty band\n• Benefit: ~$10/day savings, $300+ over 30-day holiday season"
    p.font.size = Pt(14)
    p.line_spacing = 1.3


def sensitivity_content(slide):
    """Sensitivity Analysis slide content"""
    # Scenario comparison table
    data = [
        ["Scenario", "Q*", "Change", "Profit", "Change"],
        ["Base Case (p=$5, c=$2)", "331", "—", "$809", "—"],
        ["Price → $6", "337", "+6", "$1,101", "+36%"],
        ["Cost → $2.50", "317", "-14", "$647", "-20%"],
        ["Both Changes", "325", "-6", "$936", "+16%"],
    ]
    add_table(slide, Inches(0.5), Inches(1.4), Inches(12), Inches(2.3), data)

    # Visual bars for profit
    bar_label = slide.shapes.add_textbox(Inches(0.5), Inches(4), Inches(12), Inches(0.4))
    tf = bar_label.text_frame
    p = tf.paragraphs[0]
    p.text = "PROFIT COMPARISON"
    p.font.size = Pt(16)
    p.font.bold = True

    # Base case bar
    base_bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(2), Inches(4.5), Inches(5.4), Inches(0.5))
    base_bar.fill.solid()
    base_bar.fill.fore_color.rgb = DARK_BLUE
    base_label = slide.shapes.add_textbox(Inches(0.5), Inches(4.5), Inches(1.4), Inches(0.5))
    tf = base_label.text_frame
    p = tf.paragraphs[0]
    p.text = "Base"
    p.font.size = Pt(12)
    base_val = slide.shapes.add_textbox(Inches(7.5), Inches(4.5), Inches(1), Inches(0.5))
    tf = base_val.text_frame
    p = tf.paragraphs[0]
    p.text = "$809"
    p.font.size = Pt(12)
    p.font.bold = True

    # Price increase bar
    price_bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(2), Inches(5.1), Inches(7.3), Inches(0.5))
    price_bar.fill.solid()
    price_bar.fill.fore_color.rgb = GREEN
    price_label = slide.shapes.add_textbox(Inches(0.5), Inches(5.1), Inches(1.4), Inches(0.5))
    tf = price_label.text_frame
    p = tf.paragraphs[0]
    p.text = "Price↑"
    p.font.size = Pt(12)
    price_val = slide.shapes.add_textbox(Inches(9.4), Inches(5.1), Inches(1.2), Inches(0.5))
    tf = price_val.text_frame
    p = tf.paragraphs[0]
    p.text = "$1,101"
    p.font.size = Pt(12)
    p.font.bold = True

    # Cost increase bar
    cost_bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(2), Inches(5.7), Inches(4.3), Inches(0.5))
    cost_bar.fill.solid()
    cost_bar.fill.fore_color.rgb = RED
    cost_label = slide.shapes.add_textbox(Inches(0.5), Inches(5.7), Inches(1.4), Inches(0.5))
    tf = cost_label.text_frame
    p = tf.paragraphs[0]
    p.text = "Cost↑"
    p.font.size = Pt(12)
    cost_val = slide.shapes.add_textbox(Inches(6.4), Inches(5.7), Inches(1), Inches(0.5))
    tf = cost_val.text_frame
    p = tf.paragraphs[0]
    p.text = "$647"
    p.font.size = Pt(12)
    p.font.bold = True

    # Insight
    insight = slide.shapes.add_textbox(Inches(0.5), Inches(6.5), Inches(12), Inches(0.7))
    tf = insight.text_frame
    p = tf.paragraphs[0]
    p.text = "Key Insight: Price increases (+36%) have higher upside than cost increases have downside (-20%). Test pricing power carefully."
    p.font.size = Pt(14)
    p.font.italic = True
    p.font.color.rgb = GRAY


def societal_impact_content(slide):
    """Societal Impact slide content"""
    # Impact metrics
    add_metric_box(slide, Inches(0.5), Inches(1.4), Inches(2.8), Inches(1.3), "DAILY", "~39", LIGHT_BLUE)
    add_metric_box(slide, Inches(3.6), Inches(1.4), Inches(2.8), Inches(1.3), "MONTHLY", "~1,200", LIGHT_BLUE)
    add_metric_box(slide, Inches(6.7), Inches(1.4), Inches(2.8), Inches(1.3), "MEALS", "~1,200", GREEN)
    add_metric_box(slide, Inches(9.8), Inches(1.4), Inches(2.8), Inches(1.3), "WASTE", "~120 lbs", ORANGE)

    # Triple bottom line
    tbl_title = slide.shapes.add_textbox(Inches(0.5), Inches(3), Inches(12), Inches(0.5))
    tf = tbl_title.text_frame
    p = tf.paragraphs[0]
    p.text = "TRIPLE BOTTOM LINE IMPACT"
    p.font.size = Pt(16)
    p.font.bold = True

    # People
    people_box = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.5), Inches(3.5), Inches(3.8), Inches(2))
    people_box.fill.solid()
    people_box.fill.fore_color.rgb = LIGHT_BLUE

    people_text = slide.shapes.add_textbox(Inches(0.7), Inches(3.6), Inches(3.4), Inches(1.8))
    tf = people_text.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "PEOPLE\n• Food bank recipients\n• Reduced food insecurity\n• Holiday joy for families"
    p.font.size = Pt(12)
    p.font.color.rgb = WHITE

    # Planet
    planet_box = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(4.6), Inches(3.5), Inches(3.8), Inches(2))
    planet_box.fill.solid()
    planet_box.fill.fore_color.rgb = GREEN

    planet_text = slide.shapes.add_textbox(Inches(4.8), Inches(3.6), Inches(3.4), Inches(1.8))
    tf = planet_text.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "PLANET\n• 120 lbs/month diverted\n• Lower methane emissions\n• Circular economy model"
    p.font.size = Pt(12)
    p.font.color.rgb = WHITE

    # Profit
    profit_box = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(8.7), Inches(3.5), Inches(3.8), Inches(2))
    profit_box.fill.solid()
    profit_box.fill.fore_color.rgb = ORANGE

    profit_text = slide.shapes.add_textbox(Inches(8.9), Inches(3.6), Inches(3.4), Inches(1.8))
    tf = profit_text.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "PROFIT\n• $0.50/unit salvage\n• Tax deduction benefit\n• Brand differentiation"
    p.font.size = Pt(12)
    p.font.color.rgb = WHITE

    # Enhancement ideas
    enhance = slide.shapes.add_textbox(Inches(0.5), Inches(5.8), Inches(12), Inches(1.2))
    tf = enhance.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "Enhancement Ideas: Buy-One-Give-One program, Workforce partnerships, Local sourcing, Composting, Rescue pricing"
    p.font.size = Pt(14)
    p.font.italic = True


def recommendations_content(slide):
    """Final Recommendations slide content"""
    recs = [
        ("1", "PRODUCE 331 CUPCAKES DAILY", "Maximizes profit at $809/day given demand uncertainty", GREEN),
        ("2", "IMPLEMENT PRE-ORDER SYSTEM", "Reduces σ from 50 to ~40; saves ~$10/day", LIGHT_BLUE),
        ("3", "TEST PRICING POWER", "+$1 price → +36% profit; test $5.50-$6.00", ORANGE),
        ("4", "PRIORITIZE COST CONTROL", "Profit highly sensitive to cost; negotiate suppliers", RED),
        ("5", "FORMALIZE DONATION PROGRAM", "Market community impact; differentiate brand", GREEN),
        ("6", "TRACK DEMAND DATA", "Validate μ=300, σ=50; improve forecasts", LIGHT_BLUE),
    ]

    y_start = 1.3
    for num, title, desc, color in recs:
        # Number box
        num_box = slide.shapes.add_shape(MSO_SHAPE.OVAL, Inches(0.5), Inches(y_start), Inches(0.5), Inches(0.5))
        num_box.fill.solid()
        num_box.fill.fore_color.rgb = color
        num_box.line.fill.background()

        num_text = slide.shapes.add_textbox(Inches(0.5), Inches(y_start + 0.08), Inches(0.5), Inches(0.4))
        tf = num_text.text_frame
        p = tf.paragraphs[0]
        p.text = num
        p.font.size = Pt(16)
        p.font.bold = True
        p.font.color.rgb = WHITE
        p.alignment = PP_ALIGN.CENTER

        # Title
        title_box = slide.shapes.add_textbox(Inches(1.2), Inches(y_start), Inches(11), Inches(0.4))
        tf = title_box.text_frame
        p = tf.paragraphs[0]
        p.text = title
        p.font.size = Pt(16)
        p.font.bold = True

        # Description
        desc_box = slide.shapes.add_textbox(Inches(1.2), Inches(y_start + 0.4), Inches(11), Inches(0.4))
        tf = desc_box.text_frame
        p = tf.paragraphs[0]
        p.text = desc
        p.font.size = Pt(12)
        p.font.color.rgb = GRAY

        y_start += 0.95


def appendix_content(slide):
    """Appendix slide content"""
    # Formula
    formula = slide.shapes.add_textbox(Inches(0.5), Inches(1.3), Inches(12), Inches(0.8))
    tf = formula.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "E[Profit] = p × E[Sales] + s × E[Leftover] - c × Q - g × E[Shortage]"
    p.font.size = Pt(14)
    p.font.bold = True

    # Calculation verification table
    data = [
        ["Scenario", "Q*", "z", "E[Sales]", "E[Left]", "E[Short]", "Profit"],
        ["Base Case", "331", "0.62", "292", "39", "8", "$809"],
        ["Price → $6", "337", "0.74", "293", "44", "7", "$1,101"],
        ["Cost → $2.50", "317", "0.35", "288", "29", "12", "$647"],
        ["Both Changes", "325", "0.50", "290", "35", "10", "$936"],
    ]
    add_table(slide, Inches(0.5), Inches(2.2), Inches(12), Inches(2.2), data)

    # Key formulas
    formulas = slide.shapes.add_textbox(Inches(0.5), Inches(4.7), Inches(12), Inches(2))
    tf = formulas.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "Key Relationships:"
    p.font.size = Pt(14)
    p.font.bold = True

    p2 = tf.add_paragraph()
    p2.text = "• E[Shortage] = σ × L(z), where L(z) = φ(z) - z[1 - Φ(z)] (standard normal loss function)"
    p2.font.size = Pt(12)

    p3 = tf.add_paragraph()
    p3.text = "• E[Leftover] = (Q - μ) + E[Shortage]"
    p3.font.size = Pt(12)

    p4 = tf.add_paragraph()
    p4.text = "• E[Sales] = Q - E[Leftover]"
    p4.font.size = Pt(12)

    p5 = tf.add_paragraph()
    p5.text = "• All calculations verified using proper loss function methodology"
    p5.font.size = Pt(12)
    p5.font.italic = True


# =============================================================================
# BUILD PRESENTATION
# =============================================================================

# Title slide
add_title_slide(prs, "Sweet Delights Bakery", "Holiday Cupcake Analysis\nNewsvendor Problem Solution")

# Executive Summary
add_content_slide(prs, "Executive Summary", executive_summary_content)

# Section 1: Optimal Order Quantity
add_section_slide(prs, "1. Optimal Order Quantity")
add_content_slide(prs, "Problem Parameters", parameters_content)
add_content_slide(prs, "Cost Structure Analysis", cost_structure_content)
add_content_slide(prs, "Optimal Quantity Calculation", optimal_quantity_content)
add_content_slide(prs, "Goodwill Impact on Decision", goodwill_impact_content)

# Section 2: Risk Analysis
add_section_slide(prs, "2. Risk Analysis")
add_content_slide(prs, "Risk Assessment", risk_analysis_content)
add_content_slide(prs, "Risk Mitigation Strategies", mitigation_content)

# Section 3: Sensitivity Analysis
add_section_slide(prs, "3. Sensitivity Analysis")
add_content_slide(prs, "Scenario Comparison", sensitivity_content)

# Section 4: Societal Impact
add_section_slide(prs, "4. Societal Impact")
add_content_slide(prs, "Community Impact & Triple Bottom Line", societal_impact_content)

# Recommendations
add_section_slide(prs, "Final Recommendations")
add_content_slide(prs, "Strategic Action Plan", recommendations_content)

# Appendix
add_content_slide(prs, "Appendix: Calculation Verification", appendix_content)

# Save presentation
output_path = r"C:\Users\bwilz\OneDrive\Desktop\Case V\Sweet_Delights_Analysis.pptx"
prs.save(output_path)
print(f"Presentation saved to: {output_path}")
