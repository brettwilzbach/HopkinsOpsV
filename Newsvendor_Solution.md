# Sweet Delights Bakery: Holiday Cupcake Analysis

**Repository:** [https://github.com/brettwilzbach/HopkinsOpsV.git](https://github.com/brettwilzbach/HopkinsOpsV.git)

> **Bottom Line:** Produce **331 cupcakes** daily for an expected profit of **$809/day**

---

## Executive Summary

Sweet Delights faces a classic inventory decision under uncertainty. Using the newsvendor model with goodwill effects, the bakery should prepare **331 cupcakes** daily during the holiday season. This quantity optimally balances the asymmetric costs of overstocking ($1.50/unit) versus understocking ($4.00/unit) while accounting for donation benefits and customer dissatisfaction costs.

```
╔═══════════════════════════════════════════════════════════════════════════════╗
║                           KEY METRICS DASHBOARD                               ║
╠═══════════════════════╦═══════════════════════╦═══════════════════════════════╣
║   OPTIMAL QUANTITY    ║   EXPECTED PROFIT     ║      SERVICE LEVEL            ║
║                       ║                       ║                               ║
║    ┌─────────────┐    ║    ┌─────────────┐    ║    ┌─────────────────────┐    ║
║    │     331     │    ║    │    $809     │    ║    │   ████████░░░ 73%   │    ║
║    │  cupcakes   │    ║    │   per day   │    ║    │   demand satisfied  │    ║
║    └─────────────┘    ║    └─────────────┘    ║    └─────────────────────┘    ║
╠═══════════════════════╩═══════════════════════╩═══════════════════════════════╣
║                         EXPECTED DAILY BREAKDOWN                              ║
║  ┌────────────────────────────────────────────────────────────────────────┐   ║
║  │  Sold: 292 ████████████████████████████████████████████████░░░░░░░░░   │   ║
║  │  Donated: 39 ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░████████░░░   │   ║
║  │  Unmet: 8  ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░██    │   ║
║  └────────────────────────────────────────────────────────────────────────┘   ║
╚═══════════════════════════════════════════════════════════════════════════════╝
```

---

## 1. Optimal Order Quantity

### Problem Parameters

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                            INPUT PARAMETERS                                 │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   FINANCIAL                           DEMAND                                │
│   ─────────                           ──────                                │
│   Selling Price (p)    $5.00          Mean (μ)           300 cupcakes       │
│   Production Cost (c)  $2.00          Std Dev (σ)         50 cupcakes       │
│   Salvage Value (s)    $0.50          Distribution        Normal            │
│   Shortage Penalty (g) $1.00                                                │
│                                                                             │
│   ┌─────────────────────────────────────────────────────────────────────┐   │
│   │  Unit Economics:  Revenue $5 - Cost $2 = Margin $3 per cupcake      │   │
│   └─────────────────────────────────────────────────────────────────────┘   │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

### Cost Structure Analysis

The newsvendor model balances two competing costs:

```
                    ╔═══════════════════════════════════════╗
                    ║         COST STRUCTURE ANALYSIS       ║
                    ╚═══════════════════════════════════════╝

    UNDERSTOCKING COST (Cu = $4.00)
    ════════════════════════════════════════════════════════════════
    ┌──────────────────────────────────────────────────────────────┐
    │████████████████████████████████████████████████████████████│ $4.00
    └──────────────────────────────────────────────────────────────┘
           ├─────── $3.00 ───────┤├──── $1.00 ────┤
              Lost Margin           Goodwill Loss
              (p - c)                   (g)


    OVERSTOCKING COST (Co = $1.50)
    ════════════════════════════════════════════════════════════════
    ┌─────────────────────────────────────────┐
    │████████████████████████████████████████│ $2.00 Production Cost
    └─────────────────────────────────────────┘
    ┌────────────────────┐
    │▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒│ -$0.50 Salvage Recovery
    └────────────────────┘
    ════════════════════════
    Net Overstocking: $1.50


    ┌──────────────────────────────────────────────────────────────┐
    │                    COST RATIO INSIGHT                        │
    │                                                              │
    │         Cu : Co  =  $4.00 : $1.50  =  2.67 : 1               │
    │                                                              │
    │    ▶ Understocking is 2.67× MORE COSTLY than overstocking    │
    │    ▶ This asymmetry drives the decision to stock ABOVE mean  │
    └──────────────────────────────────────────────────────────────┘
```

**Formulas:**

$$C_u = (p - c) + g = (\$5 - \$2) + \$1 = \$4.00$$

$$C_o = c - s = \$2 - \$0.50 = \$1.50$$

### Critical Ratio Calculation

The critical ratio determines the optimal probability of meeting demand:

$$CR = \frac{C_u}{C_u + C_o} = \frac{\$4.00}{\$4.00 + \$1.50} = \frac{4}{5.5} = 0.7273$$

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                        CRITICAL RATIO INTERPRETATION                        │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│    CR = 0.7273  →  Stock to satisfy 72.73% of demand scenarios              │
│                                                                             │
│    ┌─────────────────────────────────────────────────────────────────┐      │
│    │░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░│███████████████│      │
│    │◀────────── 72.73% Meet Demand ──────────────────▶│◀─ 27.27% ──▶│      │
│    │              (No Stockout)                        │  Stockout   │      │
│    └─────────────────────────────────────────────────────────────────┘      │
│                                                                             │
│    WHY NOT 100%?  Stocking for rare high-demand days wastes more money     │
│                   on average leftovers than occasional stockouts cost.      │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

### Optimal Quantity Derivation

Using the inverse normal distribution:

$$z = \Phi^{-1}(0.7273) = 0.6045$$

$$Q^* = \mu + z \cdot \sigma = 300 + (0.6045 \times 50) = 330.2 \approx \textbf{331}$$

### Expected Daily Outcomes

```
╔═══════════════════════════════════════════════════════════════════════════════╗
║                    DEMAND DISTRIBUTION & STOCKING DECISION                    ║
╚═══════════════════════════════════════════════════════════════════════════════╝

    Probability
    Density
        ▲
   0.008│                         ╭─────╮
        │                       ╱│     │╲
   0.006│                     ╱  │     │  ╲
        │                   ╱    │     │    ╲
   0.004│                 ╱      │     │      ╲
        │               ╱        │     │        ╲
   0.002│             ╱          │     │          ╲
        │           ╱────────────│─────│────────────╲
   0.000└─────────╱──────────────┴─────┴──────────────╲────────────▶ Demand
              150      200      250    300    350      400      450
                                       │      │
                                       │      └─── Q* = 331 cupcakes
                                       │           (Optimal Order)
                                       │
                                       └────────── μ = 300 cupcakes
                                                   (Mean Demand)


    ┌─────────────────────────────────────────────────────────────────────────┐
    │                        PROBABILITY ZONES                                │
    ├───────────────────────────────────┬─────────────────────────────────────┤
    │      DEMAND MET (73%)             │       STOCKOUT (27%)                │
    │  ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░  │  ████████████████████               │
    │                                   │                                     │
    │  • All customers served           │  • Some customers turned away       │
    │  • Possible leftover donations    │  • Lost sales + goodwill penalty    │
    │  • Full revenue capture           │  • Reputation risk                  │
    └───────────────────────────────────┴─────────────────────────────────────┘
```

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                      EXPECTED DAILY OUTCOMES                                │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   CUPCAKE FLOW DIAGRAM                                                      │
│   ════════════════════                                                      │
│                                                                             │
│        Production                    Outcomes                               │
│       ┌─────────┐                                                           │
│       │   331   │────┬────────────────────────────────▶ SOLD: 292 (88%)     │
│       │ baked   │    │                                                      │
│       └─────────┘    ├────────────────────────────────▶ DONATED: 39 (12%)   │
│                      │                                                      │
│                      └────────────────────────────────▶ UNMET: 8 customers  │
│                                                          (demand > supply)  │
│                                                                             │
│   PROFIT WATERFALL                                                          │
│   ════════════════                                                          │
│                                                                             │
│   Revenue    +$1,460 │████████████████████████████████████████████████│     │
│   Salvage      +$20  │██│                                                   │
│   Cost        -$662  │░░░░░░░░░░░░░░░░░░░░░░░░░░░░░│                        │
│   Shortage      -$8  │░│                                                    │
│              ────────┼──────────────────────────────────────────────────    │
│   PROFIT      =$809  │████████████████████████████████│                     │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

| Outcome | Expected Value | Calculation |
|:--------|---------------:|:------------|
| Sales | ~292 cupcakes | E[min(D, Q)] using loss function |
| Leftovers (donated) | ~39 cupcakes | Q - E[Sales] |
| Unmet demand | ~8 cupcakes | E[max(D-Q, 0)] |
| **Daily Profit** | **$809** | 5(292) + 0.5(39) - 2(331) - 1(8) |

### How Goodwill Effects Shape the Decision

```
╔═══════════════════════════════════════════════════════════════════════════════╗
║                    GOODWILL IMPACT ANALYSIS                                   ║
╠═══════════════════════════════════════════════════════════════════════════════╣
║                                                                               ║
║   WITHOUT GOODWILL EFFECTS              WITH GOODWILL EFFECTS                 ║
║   ════════════════════════              ═════════════════════                 ║
║                                                                               ║
║   Cu = $3.00                            Cu = $4.00                            ║
║   (margin only)                         (+$1 shortage penalty)                ║
║   ┌───────────────────────┐             ┌───────────────────────────────┐     ║
║   │███████████████████████│             │███████████████████████████████│     ║
║   └───────────────────────┘             └───────────────────────────────┘     ║
║                                                                               ║
║   Co = $2.00                            Co = $1.50                            ║
║   (full production loss)                (-$0.50 donation salvage)             ║
║   ┌───────────────────────┐             ┌─────────────────────┐               ║
║   │███████████████████████│             │█████████████████████│               ║
║   └───────────────────────┘             └─────────────────────┘               ║
║                                                                               ║
║   CR = 0.600                            CR = 0.727                            ║
║   Q* = 313 cupcakes                     Q* = 331 cupcakes                     ║
║                                                                               ║
╠═══════════════════════════════════════════════════════════════════════════════╣
║                           QUANTITY SHIFT VISUALIZATION                        ║
║                                                                               ║
║        300        310        320        330        340                        ║
║         │          │          │          │          │                         ║
║         ├──────────┼──────────┼──────────┼──────────┤                         ║
║                    ▼                     ▼                                    ║
║                   313                   331                                   ║
║                    │◀────── +18 units ──────▶│                                ║
║                    │         (+5.8%)         │                                ║
║                                                                               ║
║   ┌─────────────────────────────────────────────────────────────────────┐     ║
║   │  INSIGHT: Goodwill effects push optimal quantity UP because:        │     ║
║   │  • Shortage penalty (+$1) increases cost of running out             │     ║
║   │  • Donation benefit (-$0.50) reduces cost of excess inventory       │     ║
║   │  • Combined effect: More aggressive stocking is economically optimal│     ║
║   └─────────────────────────────────────────────────────────────────────┘     ║
╚═══════════════════════════════════════════════════════════════════════════════╝
```

---

## 2. Risk Analysis

### Risk Assessment Matrix

```
╔═══════════════════════════════════════════════════════════════════════════════╗
║                            RISK HEAT MAP                                      ║
╠═══════════════════════════════════════════════════════════════════════════════╣
║                                                                               ║
║                    LIKELIHOOD                                                 ║
║                    Low         Medium        High                             ║
║              ┌─────────────┬─────────────┬─────────────┐                      ║
║        High  │             │  STOCKOUT   │             │                      ║
║              │             │  27% prob   │             │                      ║
║    I         │             │  $4/unit    │             │                      ║
║    M         ├─────────────┼─────────────┼─────────────┤                      ║
║    P    Med  │             │             │  OVERSTOCK  │                      ║
║    A         │             │             │  73% prob   │                      ║
║    C         │             │             │  $1.50/unit │                      ║
║    T         ├─────────────┼─────────────┼─────────────┤                      ║
║        Low   │  Supplier   │  Demand     │             │                      ║
║              │  disruption │  forecast   │             │                      ║
║              │             │  drift      │             │                      ║
║              └─────────────┴─────────────┴─────────────┘                      ║
║                                                                               ║
║   Legend:  ■ Critical (address immediately)                                   ║
║            ▓ Moderate (monitor and mitigate)                                  ║
║            ░ Low (acceptable risk)                                            ║
╚═══════════════════════════════════════════════════════════════════════════════╝
```

### Understocking Risk Deep Dive

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                         UNDERSTOCKING RISK                                  │
│                      (Demand Exceeds Supply)                                │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   PROBABILITY: 27%  (approximately 8 days per month)                        │
│                                                                             │
│   FINANCIAL IMPACT                                                          │
│   ┌─────────────────────────────────────────────────────────────────────┐   │
│   │  Per Unit:    $4.00  =  $3.00 margin  +  $1.00 goodwill penalty     │   │
│   │  Expected:    8 units × $4.00 = $32/day average shortage cost       │   │
│   └─────────────────────────────────────────────────────────────────────┘   │
│                                                                             │
│   SCENARIO: HIGH-DEMAND DAY (D = 350, +1σ above mean)                       │
│   ────────────────────────────────────────────────────                      │
│                                                                             │
│   Demand:    350 cupcakes                                                   │
│   Supply:    331 cupcakes                                                   │
│   Shortage:   19 cupcakes                                                   │
│                                                                             │
│   ┌─────────────────────────────────────────────────────────────────────┐   │
│   │  Lost Revenue:        19 × $5.00 =     $95.00                       │   │
│   │  Saved Cost:          19 × $2.00 =    -$38.00                       │   │
│   │  Goodwill Penalty:    19 × $1.00 =     $19.00                       │   │
│   │  ─────────────────────────────────────────────                      │   │
│   │  Net Shortage Cost:                    $76.00                       │   │
│   └─────────────────────────────────────────────────────────────────────┘   │
│                                                                             │
│   NON-FINANCIAL IMPACTS                                                     │
│   • Customer disappointment during emotional holiday shopping               │
│   • Negative word-of-mouth ("They're always sold out!")                     │
│   • Lost opportunity to convert first-time buyers to regulars               │
│   • Damage to brand reliability perception                                  │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

### Overstocking Risk Deep Dive

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                          OVERSTOCKING RISK                                  │
│                       (Supply Exceeds Demand)                               │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   PROBABILITY: 73%  (approximately 22 days per month)                       │
│                                                                             │
│   FINANCIAL IMPACT                                                          │
│   ┌─────────────────────────────────────────────────────────────────────┐   │
│   │  Per Unit:    $1.50  =  $2.00 cost  -  $0.50 salvage                │   │
│   │  Expected:    39 units × $1.50 = $58.50/day average excess cost     │   │
│   └─────────────────────────────────────────────────────────────────────┘   │
│                                                                             │
│   SCENARIO: LOW-DEMAND DAY (D = 250, -1σ below mean)                        │
│   ───────────────────────────────────────────────────                       │
│                                                                             │
│   Demand:    250 cupcakes                                                   │
│   Supply:    331 cupcakes                                                   │
│   Excess:     81 cupcakes                                                   │
│                                                                             │
│   ┌─────────────────────────────────────────────────────────────────────┐   │
│   │  Production Cost:     81 × $2.00 =    $162.00                       │   │
│   │  Salvage Recovery:    81 × $0.50 =    -$40.50                       │   │
│   │  ─────────────────────────────────────────────                      │   │
│   │  Net Overstocking Cost:               $121.50                       │   │
│   └─────────────────────────────────────────────────────────────────────┘   │
│                                                                             │
│   MITIGATING FACTORS (Why overstocking is "less bad")                       │
│   • Donations generate community goodwill and positive PR                   │
│   • Tax deduction on donated goods provides additional offset               │
│   • No lasting customer relationship damage                                 │
│   • Unsold inventory doesn't create future obligations                      │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

### Risk Trade-off Visualization

```
╔═══════════════════════════════════════════════════════════════════════════════╗
║                    PROFIT CURVE & RISK TRADE-OFF                              ║
╚═══════════════════════════════════════════════════════════════════════════════╝

    Expected
    Profit ($)
        │
    900 ┤                           ╭──────╮
        │                         ╱   ●    ╲
    850 ┤                       ╱  Q*=331   ╲
        │                     ╱    $809      ╲
    800 ┤                   ╱                  ╲
        │                 ╱                      ╲
    750 ┤               ╱                          ╲
        │             ╱                              ╲
    700 ┤           ╱                                  ╲
        │         ╱                                      ╲
    650 ┤       ╱                                          ╲
        │     ╱                                              ╲
    600 ┤   ╱                                                  ╲
        │ ╱                                                      ╲
    550 ┼─────┬─────┬─────┬─────┬─────┬─────┬─────┬─────┬─────┬─────▶ Q
           260   280   300   320   340   360   380   400
                              │     │
                              │     └── Optimal Q* = 331
                              │
                              └──────── Mean Demand μ = 300

    ┌────────────────────────────────────────────────────────────────────────┐
    │  CURVE INSIGHTS:                                                       │
    │                                                                        │
    │  • LEFT of peak: Steep decline — understocking penalties dominate      │
    │  • RIGHT of peak: Gradual decline — overstocking costs accumulate      │
    │  • Asymmetry reflects 2.67:1 cost ratio (Cu:Co)                        │
    │  • Optimal point is RIGHT of mean (331 > 300) due to cost asymmetry    │
    └────────────────────────────────────────────────────────────────────────┘
```

### Mitigation Strategies

```
╔═══════════════════════════════════════════════════════════════════════════════╗
║                         RISK MITIGATION FRAMEWORK                             ║
╠═══════════════════════════════════════════════════════════════════════════════╣
║                                                                               ║
║   STRATEGY          │ MECHANISM              │ IMPACT         │ EFFORT       ║
║   ══════════════════╪════════════════════════╪════════════════╪═════════════  ║
║                     │                        │                │              ║
║   1. PRE-ORDERS     │ Converts uncertain     │ ████████ High  │ ███ Low      ║
║      ┌────────┐     │ demand to confirmed    │                │              ║
║      │ QUICK  │     │ orders; reduces σ      │ Reduces σ by   │ Online form  ║
║      │  WIN   │     │ from 50 to ~40         │ ~20%           │ + discount   ║
║      └────────┘     │                        │                │              ║
║   ──────────────────┼────────────────────────┼────────────────┼────────────  ║
║   2. DYNAMIC        │ Bake in batches:       │ ██████ Medium  │ ████ Medium  ║
║      BATCHING       │ 250 at open, 81 if     │                │              ║
║                     │ morning sales strong   │ Cuts overstock │ Requires     ║
║                     │                        │ risk by ~40%   │ flexibility  ║
║   ──────────────────┼────────────────────────┼────────────────┼────────────  ║
║   3. DEMAND         │ Track weather, events, │ █████ Medium   │ █████ Medium ║
║      MONITORING     │ social media; adjust   │                │              ║
║                     │ next-day production    │ Improves       │ Data         ║
║                     │                        │ forecast 15%   │ collection   ║
║   ──────────────────┼────────────────────────┼────────────────┼────────────  ║
║   4. PRODUCT        │ Repurpose unsold:      │ █████ Medium   │ ███ Low      ║
║      FLEXIBILITY    │ cake pops, trifles,    │                │              ║
║                     │ bread pudding          │ Increases      │ Recipe       ║
║                     │                        │ salvage to $1  │ development  ║
║   ──────────────────┼────────────────────────┼────────────────┼────────────  ║
║   5. CORPORATE      │ Standing orders with   │ ██████ Medium  │ ██████ High  ║
║      PARTNERSHIPS   │ offices for meetings   │                │              ║
║                     │ and holiday parties    │ Guaranteed     │ Sales        ║
║                     │                        │ base demand    │ outreach     ║
║                                                                               ║
╚═══════════════════════════════════════════════════════════════════════════════╝
```

**Pre-Order System Deep Dive:**

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                     PRE-ORDER IMPACT ANALYSIS                               │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   CURRENT STATE                         WITH 20% PRE-ORDERS                 │
│   ═════════════                         ════════════════════                │
│                                                                             │
│   Total Demand: 300 ± 50                Pre-ordered: 60 (certain)           │
│   (all uncertain)                       Uncertain: 240 ± 40                 │
│                                                                             │
│        ┌────────────────────┐                ┌─────────────────────┐        │
│        │░░░░░░░░░░░░░░░░░░░░│                │████████│░░░░░░░░░░░░│        │
│        │     300 ± 50       │                │   60   │  240 ± 40  │        │
│        │   (uncertain)      │                │(certain) (uncertain)│        │
│        └────────────────────┘                └─────────────────────┘        │
│                                                                             │
│   Buffer needed: 31 units               Buffer needed: 25 units             │
│   Q* = 331                              Q* = 60 + 265 = 325                 │
│                                                                             │
│   ┌─────────────────────────────────────────────────────────────────────┐   │
│   │  BENEFIT: Reduce average daily overstock cost by ~$10               │   │
│   │           Annual savings potential: $300+ during 30-day season      │   │
│   └─────────────────────────────────────────────────────────────────────┘   │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

---

## 3. Sensitivity Analysis

### Parameter Impact Overview

```
╔═══════════════════════════════════════════════════════════════════════════════╗
║                     SENSITIVITY SPIDER DIAGRAM                                ║
╚═══════════════════════════════════════════════════════════════════════════════╝

                              Higher Q*
                                 ▲
                                 │
                    Price ↑      │      ◄── Shortage penalty ↑
                   (+6 units)────┼────(pushes Q* higher)
                                 │
                                 │
    ◄─────────────────────── Q* = 331 ───────────────────────►
                           (Base Case)
                                 │
                                 │
                    Cost ↑ ──────┼────► Salvage ↓
                  (-14 units)    │     (pushes Q* lower)
                                 │
                                 ▼
                              Lower Q*


    ┌──────────────────────────────────────────────────────────────────────────┐
    │                      DIRECTIONAL IMPACTS                                 │
    ├──────────────────────────────────────────────────────────────────────────┤
    │  Parameter Change          │  Q* Impact  │  Profit Impact  │  Intuition │
    │  ═══════════════════════════════════════════════════════════════════════ │
    │  Price ↑ ($5 → $6)         │    +6       │    +$292 (+36%) │  Higher    │
    │                            │             │                 │  margin =  │
    │                            │             │                 │  stock more│
    │  ─────────────────────────────────────────────────────────────────────── │
    │  Cost ↑ ($2 → $2.50)       │   -14       │    -$162 (-20%) │  Higher    │
    │                            │             │                 │  cost =    │
    │                            │             │                 │  stock less│
    └──────────────────────────────────────────────────────────────────────────┘
```

### Scenario A: Selling Price Increases to $6

| Parameter | Base Case | Scenario A | Change |
|:----------|----------:|-----------:|:------:|
| Selling Price | $5.00 | $6.00 | +$1.00 |
| Cu | $4.00 | $5.00 | +$1.00 |
| Co | $1.50 | $1.50 | — |
| Critical Ratio | 0.7273 | 0.7692 | +0.042 |
| z-score | 0.6045 | 0.7356 | +0.131 |
| **Optimal Q** | **331** | **337** | **+6** |
| **Expected Profit** | **$809** | **$1,101** | **+36%** |

**Insight:** Higher margins make each missed sale more costly, justifying additional inventory. The bakery should stock more aggressively when prices are higher.

### Scenario B: Production Cost Increases to $2.50

| Parameter | Base Case | Scenario B | Change |
|:----------|----------:|-----------:|:------:|
| Production Cost | $2.00 | $2.50 | +$0.50 |
| Cu | $4.00 | $3.50 | -$0.50 |
| Co | $1.50 | $2.00 | +$0.50 |
| Critical Ratio | 0.7273 | 0.6364 | -0.091 |
| z-score | 0.6045 | 0.3488 | -0.256 |
| **Optimal Q** | **331** | **317** | **-14** |
| **Expected Profit** | **$809** | **$647** | **-20%** |

**Insight:** Higher costs make overstocking more painful, pushing toward conservative ordering. The 14-unit reduction reflects increased sensitivity to unsold inventory.

### Combined Sensitivity Summary

```
╔═══════════════════════════════════════════════════════════════════════════════╗
║                       SCENARIO COMPARISON DASHBOARD                           ║
╠═══════════════════════════════════════════════════════════════════════════════╣
║                                                                               ║
║   OPTIMAL QUANTITY BY SCENARIO                                                ║
║   ────────────────────────────                                                ║
║                                                                               ║
║        310      315      320      325      330      335      340              ║
║         │        │        │        │        │        │        │               ║
║         ├────────┼────────┼────────┼────────┼────────┼────────┤               ║
║         │        ▼        │        ▼        │   ▼    │  ▼     │               ║
║         │       317       │       325       │  331   │ 337    │               ║
║         │     Cost↑       │     Both        │ Base   │Price↑  │               ║
║         │    (-14)        │     (-6)        │        │ (+6)   │               ║
║                                                                               ║
║   EXPECTED PROFIT BY SCENARIO                                                 ║
║   ───────────────────────────                                                 ║
║                                                                               ║
║   $1,200 ┤                                           ┌─────────┐              ║
║          │                                           │ $1,101  │ ▲ +36%      ║
║   $1,000 ┤                          ┌─────────┐      │         │              ║
║          │                          │  $936   │      │         │ ▲ +16%      ║
║     $800 ┤         ┌─────────┐      │         │      │         │              ║
║          │         │  $809   │      │         │      │         │ ── Base     ║
║     $600 ┤┌───────┐│         │      │         │      │         │              ║
║          ││ $647  ││         │      │         │      │         │ ▼ -20%      ║
║     $400 ┤│       ││         │      │         │      │         │              ║
║          ││       ││         │      │         │      │         │              ║
║     $200 ┤│       ││         │      │         │      │         │              ║
║          ││       ││         │      │         │      │         │              ║
║       $0 ┼┴───────┴┴─────────┴──────┴─────────┴──────┴─────────┴───           ║
║           Cost↑     Base         Both        Price↑                           ║
║          ($2.50)   ($5,$2)    ($6,$2.50)      ($6)                            ║
║                                                                               ║
╠═══════════════════════════════════════════════════════════════════════════════╣
║  KEY INSIGHT: Price increases have HIGHER upside (+36%) than cost increases  ║
║               have downside (-20%). However, price changes may affect demand  ║
║               elasticity—test carefully before permanent implementation.      ║
╚═══════════════════════════════════════════════════════════════════════════════╝
```

**Key Finding:** Profitability is more sensitive to cost increases (-20%) than to equivalent price increases (+36%). A $0.50 cost increase erodes profit by $162/day, while a $1.00 price increase adds $292/day. Cost control and supplier negotiations may deliver more value than price adjustments, which also risk reducing demand volume.

---

## 4. Societal Impact

### The Value of Donation

```
╔═══════════════════════════════════════════════════════════════════════════════╗
║                        COMMUNITY IMPACT DASHBOARD                             ║
╠═══════════════════════════════════════════════════════════════════════════════╣
║                                                                               ║
║   ┌─────────────┐  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐         ║
║   │    ~39      │  │   ~1,200    │  │   ~1,200    │  │   ~120 lbs  │         ║
║   │  cupcakes   │  │  cupcakes   │  │   dessert   │  │    food     │         ║
║   │   daily     │  │  monthly    │  │  servings   │  │   saved     │         ║
║   └─────────────┘  └─────────────┘  └─────────────┘  └─────────────┘         ║
║       DONATED         SEASONAL         MEALS           WASTE                  ║
║       DAILY           TOTAL          SUPPORTED        DIVERTED                ║
║                                                                               ║
╠═══════════════════════════════════════════════════════════════════════════════╣
║                                                                               ║
║   TRIPLE BOTTOM LINE IMPACT                                                   ║
║   ═════════════════════════                                                   ║
║                                                                               ║
║   PEOPLE                  PLANET                  PROFIT                      ║
║   ────────────────────────────────────────────────────────────────           ║
║   ┌─────────────────┐     ┌─────────────────┐     ┌─────────────────┐        ║
║   │ • Food bank     │     │ • 120 lbs/month │     │ • $0.50/unit    │        ║
║   │   recipients    │     │   from landfill │     │   salvage value │        ║
║   │ • Reduced food  │     │ • Lower methane │     │ • Tax deduction │        ║
║   │   insecurity    │     │   emissions     │     │   opportunity   │        ║
║   │ • Holiday joy   │     │ • Circular      │     │ • Brand         │        ║
║   │   for families  │     │   economy model │     │   differentiate │        ║
║   └─────────────────┘     └─────────────────┘     └─────────────────┘        ║
║                                                                               ║
╚═══════════════════════════════════════════════════════════════════════════════╝
```

| Benefit Category | Impact |
|:-----------------|:-------|
| **Food Security** | Reliable daily supply to food banks during high-need holiday period |
| **Waste Reduction** | Diverts ~120 lbs monthly from landfills; reduces methane emissions |
| **Community Building** | Strengthens nonprofit partnerships; generates authentic goodwill |
| **Tax Benefits** | Charitable deductions partially offset inventory losses |
| **Brand Value** | Differentiates Sweet Delights as a socially responsible business |

### Recommendations for Enhanced Impact

```
╔═══════════════════════════════════════════════════════════════════════════════╗
║                    ENHANCED SOCIAL IMPACT INITIATIVES                         ║
╠═══════════════════════════════════════════════════════════════════════════════╣
║                                                                               ║
║  1. "BUY ONE, GIVE ONE" PROGRAM                                               ║
║  ─────────────────────────────                                                ║
║  ┌───────────────────────────────────────────────────────────────────────┐   ║
║  │  Customer buys          Bakery donates         Impact                 │   ║
║  │  ┌─────────────┐        ┌─────────────┐        ┌─────────────┐        │   ║
║  │  │  12 cupcakes│───────▶│  +1 cupcake │───────▶│ +50% more   │        │   ║
║  │  │  (1 dozen)  │        │  to food bank│       │ donations   │        │   ║
║  │  └─────────────┘        └─────────────┘        └─────────────┘        │   ║
║  │  Cost: ~$2/dozen sold   Engages customers in giving                   │   ║
║  └───────────────────────────────────────────────────────────────────────┘   ║
║                                                                               ║
║  2. WORKFORCE DEVELOPMENT PARTNERSHIP                                         ║
║  ────────────────────────────────────                                         ║
║  Partner with local job training programs to offer baking apprenticeships.   ║
║  Addresses root causes of food insecurity while building talent pipeline.    ║
║                                                                               ║
║  3. LOCAL SOURCING INITIATIVE                                                 ║
║  ────────────────────────────                                                 ║
║  Source eggs, flour, dairy from regional farms. Publish sourcing info.       ║
║  Reduces transportation emissions; supports local agricultural economy.      ║
║                                                                               ║
║  4. COMPOSTING PROGRAM                                                        ║
║  ────────────────────                                                         ║
║  Partner with community gardens for non-donatable scraps.                    ║
║  Creates closed-loop system; returns nutrients to local food production.     ║
║                                                                               ║
║  5. RESCUE PRICING                                                            ║
║  ────────────────                                                             ║
║  Offer 50% discount on remaining cupcakes 1 hour before close.               ║
║  Captures revenue; ensures freshness; expands access to price-sensitive      ║
║  customers while still reserving truly unsold items for donation.            ║
║                                                                               ║
╚═══════════════════════════════════════════════════════════════════════════════╝
```

### Donation Program Value Chain

```
    ┌──────────────────────────────────────────────────────────────────────────┐
    │                    DONATION VALUE CHAIN                                  │
    └──────────────────────────────────────────────────────────────────────────┘

    UNSOLD              FOOD                COMMUNITY           BRAND
    INVENTORY           BANK                GOODWILL            LOYALTY
    ═══════════         ════════            ══════════          ═══════════

    ┌─────────┐         ┌─────────┐         ┌─────────┐         ┌─────────┐
    │         │         │         │         │         │         │         │
    │  ~39    │────────▶│ Local   │────────▶│ Positive│────────▶│ Repeat  │
    │cupcakes │         │ Partner │         │  Word   │         │Customers│
    │ /day    │         │         │         │ of Mouth│         │         │
    │         │         │         │         │         │         │         │
    └─────────┘         └─────────┘         └─────────┘         └─────────┘
         │                   │                   │                   │
         ▼                   ▼                   ▼                   ▼
    ┌─────────┐         ┌─────────┐         ┌─────────┐         ┌─────────┐
    │ Waste   │         │ Hunger  │         │ Local   │         │ Premium │
    │ Avoided │         │ Relief  │         │ Media   │         │ Pricing │
    │         │         │         │         │ Coverage│         │ Power   │
    │ Tax     │         │Nutrition│         │         │         │         │
    │Deduction│         │ Support │         │Community│         │ Higher  │
    │         │         │         │         │Recognit.│         │ Margins │
    └─────────┘         └─────────┘         └─────────┘         └─────────┘

    ┌──────────────────────────────────────────────────────────────────────────┐
    │  VIRTUOUS CYCLE: Doing good → Brand strength → Customer loyalty →       │
    │                  Higher sales → More donations → Doing more good         │
    └──────────────────────────────────────────────────────────────────────────┘
```

---

## Final Recommendations

```
╔═══════════════════════════════════════════════════════════════════════════════╗
║                                                                               ║
║                    STRATEGIC ACTION PLAN                                      ║
║                    Sweet Delights Holiday Season                              ║
║                                                                               ║
╠═══════════════════════════════════════════════════════════════════════════════╣
║                                                                               ║
║  ┌─────┬──────────────────────────────────────────────────────────────────┐  ║
║  │  1  │  PRODUCE 331 CUPCAKES DAILY                            IMMEDIATE │  ║
║  │     │  ────────────────────────────────────────────────────────────────│  ║
║  │     │  This quantity maximizes expected profit at $809/day given the   │  ║
║  │     │  demand uncertainty (μ=300, σ=50) and cost structure.            │  ║
║  │     │                                                                  │  ║
║  │     │  Expected outcomes: 292 sold, 39 donated, 8 unmet               │  ║
║  └─────┴──────────────────────────────────────────────────────────────────┘  ║
║                                                                               ║
║  ┌─────┬──────────────────────────────────────────────────────────────────┐  ║
║  │  2  │  IMPLEMENT PRE-ORDER SYSTEM                            QUICK WIN │  ║
║  │     │  ────────────────────────────────────────────────────────────────│  ║
║  │     │  Convert uncertain demand to confirmed sales with 5-10%          │  ║
║  │     │  discount. Target: 20% of daily volume as pre-orders.            │  ║
║  │     │                                                                  │  ║
║  │     │  Impact: Reduces σ from 50 to ~40, saving ~$10/day              │  ║
║  └─────┴──────────────────────────────────────────────────────────────────┘  ║
║                                                                               ║
║  ┌─────┬──────────────────────────────────────────────────────────────────┐  ║
║  │  3  │  TEST PRICING POWER                                    HIGH ROI  │  ║
║  │     │  ────────────────────────────────────────────────────────────────│  ║
║  │     │  Sensitivity analysis shows $1 price increase → +36% profit.     │  ║
║  │     │  Test customer response to $5.50 or $6.00 during peak demand.    │  ║
║  │     │                                                                  │  ║
║  │     │  Potential: +$292/day if price elasticity allows                │  ║
║  └─────┴──────────────────────────────────────────────────────────────────┘  ║
║                                                                               ║
║  ┌─────┬──────────────────────────────────────────────────────────────────┐  ║
║  │  4  │  PRIORITIZE COST CONTROL                               ONGOING   │  ║
║  │     │  ────────────────────────────────────────────────────────────────│  ║
║  │     │  Profit is highly sensitive to production costs (-20% impact     │  ║
║  │     │  from $0.50 cost increase). Negotiate supplier contracts;        │  ║
║  │     │  optimize ingredient usage; reduce waste in production.          │  ║
║  └─────┴──────────────────────────────────────────────────────────────────┘  ║
║                                                                               ║
║  ┌─────┬──────────────────────────────────────────────────────────────────┐  ║
║  │  5  │  FORMALIZE DONATION PROGRAM                            BRAND     │  ║
║  │     │  ────────────────────────────────────────────────────────────────│  ║
║  │     │  Market the community impact. Create signage, social media       │  ║
║  │     │  content, and local press outreach. Authentic social             │  ║
║  │     │  responsibility differentiates the brand in crowded market.      │  ║
║  └─────┴──────────────────────────────────────────────────────────────────┘  ║
║                                                                               ║
║  ┌─────┬──────────────────────────────────────────────────────────────────┐  ║
║  │  6  │  TRACK DEMAND DATA                                     LEARNING  │  ║
║  │     │  ────────────────────────────────────────────────────────────────│  ║
║  │     │  Validate μ=300, σ=50 assumptions with actual sales data.        │  ║
║  │     │  Record daily demand, weather, events. Small forecast            │  ║
║  │     │  improvements translate directly to higher profits.              │  ║
║  └─────┴──────────────────────────────────────────────────────────────────┘  ║
║                                                                               ║
╚═══════════════════════════════════════════════════════════════════════════════╝
```

---

## Appendix: Complete Calculation Verification

### Expected Profit Formula

$$E[\pi] = p \cdot E[\text{Sales}] + s \cdot E[\text{Leftover}] - c \cdot Q - g \cdot E[\text{Shortage}]$$

**Key Relationships:**
- $E[\text{Shortage}] = \sigma \cdot L(z)$ where $L(z) = \phi(z) - z[1 - \Phi(z)]$ is the standard normal loss function
- $E[\text{Leftover}] = (Q - \mu) + E[\text{Shortage}]$
- $E[\text{Sales}] = Q - E[\text{Leftover}]$

### Base Case Verification (p=$5, c=$2, s=$0.50, g=$1)

```
┌────────────────────────────────────────────────────────────────────┐
│  Q* = 331    z = (331-300)/50 = 0.62                               │
├────────────────────────────────────────────────────────────────────┤
│  φ(0.62) = 0.3271          Φ(0.62) = 0.7324                        │
│  L(0.62) = 0.3271 - 0.62(1 - 0.7324) = 0.3271 - 0.1661 = 0.1610    │
├────────────────────────────────────────────────────────────────────┤
│  E[Shortage]  = 50 × 0.1610 = 8.05 cupcakes                        │
│  E[Leftover]  = (331 - 300) + 8.05 = 39.05 cupcakes                │
│  E[Sales]     = 331 - 39.05 = 291.95 cupcakes                      │
├────────────────────────────────────────────────────────────────────┤
│  Revenue:     5 × 291.95    = $1,459.75                            │
│  Salvage:     0.5 × 39.05   = $   19.53                            │
│  Cost:        2 × 331       = $  662.00                            │
│  Shortage:    1 × 8.05      = $    8.05                            │
├────────────────────────────────────────────────────────────────────┤
│  PROFIT = 1,459.75 + 19.53 - 662.00 - 8.05 = $809.23 ≈ $809        │
└────────────────────────────────────────────────────────────────────┘
```

### Scenario A Verification (p=$6, c=$2, s=$0.50, g=$1)

```
┌────────────────────────────────────────────────────────────────────┐
│  Cu = $5, Co = $1.50, CR = 0.7692, z = 0.736                       │
│  Q* = 300 + 0.736(50) = 337                                        │
├────────────────────────────────────────────────────────────────────┤
│  φ(0.74) = 0.3034          Φ(0.74) = 0.7704                        │
│  L(0.74) = 0.3034 - 0.74(0.2296) = 0.1334                          │
├────────────────────────────────────────────────────────────────────┤
│  E[Shortage]  = 50 × 0.1334 = 6.67 cupcakes                        │
│  E[Leftover]  = (337 - 300) + 6.67 = 43.67 cupcakes                │
│  E[Sales]     = 337 - 43.67 = 293.33 cupcakes                      │
├────────────────────────────────────────────────────────────────────┤
│  Revenue:     6 × 293.33    = $1,760.00                            │
│  Salvage:     0.5 × 43.67   = $   21.84                            │
│  Cost:        2 × 337       = $  674.00                            │
│  Shortage:    1 × 6.67      = $    6.67                            │
├────────────────────────────────────────────────────────────────────┤
│  PROFIT = 1,760.00 + 21.84 - 674.00 - 6.67 = $1,101.17 ≈ $1,101    │
└────────────────────────────────────────────────────────────────────┘
```

### Scenario B Verification (p=$5, c=$2.50, s=$0.50, g=$1)

```
┌────────────────────────────────────────────────────────────────────┐
│  Cu = $3.50, Co = $2.00, CR = 0.6364, z = 0.349                    │
│  Q* = 300 + 0.349(50) = 317                                        │
├────────────────────────────────────────────────────────────────────┤
│  φ(0.35) = 0.3752          Φ(0.35) = 0.6368                        │
│  L(0.35) = 0.3752 - 0.35(0.3632) = 0.2481                          │
├────────────────────────────────────────────────────────────────────┤
│  E[Shortage]  = 50 × 0.2481 = 12.41 cupcakes                       │
│  E[Leftover]  = (317 - 300) + 12.41 = 29.41 cupcakes               │
│  E[Sales]     = 317 - 29.41 = 287.59 cupcakes                      │
├────────────────────────────────────────────────────────────────────┤
│  Revenue:     5 × 287.59    = $1,437.95                            │
│  Salvage:     0.5 × 29.41   = $   14.71                            │
│  Cost:        2.5 × 317     = $  792.50                            │
│  Shortage:    1 × 12.41     = $   12.41                            │
├────────────────────────────────────────────────────────────────────┤
│  PROFIT = 1,437.95 + 14.71 - 792.50 - 12.41 = $647.75 ≈ $647       │
└────────────────────────────────────────────────────────────────────┘
```

### Combined Scenario Verification (p=$6, c=$2.50, s=$0.50, g=$1)

```
┌────────────────────────────────────────────────────────────────────┐
│  Cu = $4.50, Co = $2.00, CR = 0.6923, z = 0.502                    │
│  Q* = 300 + 0.502(50) = 325                                        │
├────────────────────────────────────────────────────────────────────┤
│  φ(0.50) = 0.3521          Φ(0.50) = 0.6915                        │
│  L(0.50) = 0.3521 - 0.50(0.3085) = 0.1979                          │
├────────────────────────────────────────────────────────────────────┤
│  E[Shortage]  = 50 × 0.1979 = 9.90 cupcakes                        │
│  E[Leftover]  = (325 - 300) + 9.90 = 34.90 cupcakes                │
│  E[Sales]     = 325 - 34.90 = 290.10 cupcakes                      │
├────────────────────────────────────────────────────────────────────┤
│  Revenue:     6 × 290.10    = $1,740.60                            │
│  Salvage:     0.5 × 34.90   = $   17.45                            │
│  Cost:        2.5 × 325     = $  812.50                            │
│  Shortage:    1 × 9.90      = $    9.90                            │
├────────────────────────────────────────────────────────────────────┤
│  PROFIT = 1,740.60 + 17.45 - 812.50 - 9.90 = $935.65 ≈ $936        │
└────────────────────────────────────────────────────────────────────┘
```

### Summary of All Scenarios

| Scenario | Q* | z | E[Sales] | E[Leftover] | E[Shortage] | Expected Profit |
|:---------|---:|----:|---------:|------------:|------------:|----------------:|
| Base Case | 331 | 0.62 | 292 | 39 | 8 | **$809** |
| Price → $6 | 337 | 0.74 | 293 | 44 | 7 | **$1,101** |
| Cost → $2.50 | 317 | 0.35 | 288 | 29 | 12 | **$647** |
| Both Changes | 325 | 0.50 | 290 | 35 | 10 | **$936** |

### Standard Normal Distribution Reference Values

| z | φ(z) | Φ(z) | L(z) |
|----:|-----:|-----:|-----:|
| 0.35 | 0.3752 | 0.6368 | 0.2481 |
| 0.50 | 0.3521 | 0.6915 | 0.1979 |
| 0.62 | 0.3271 | 0.7324 | 0.1610 |
| 0.74 | 0.3034 | 0.7704 | 0.1334 |

---

*Analysis prepared using the newsvendor model framework with proper loss function calculations for expected values under normally distributed demand.*
