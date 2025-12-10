# Sweet Delights: Holiday Cupcake Analysis

## Bottom Line

**Produce 331 cupcakes daily. Expected profit: $809/day.**

---

## 1. Optimal Quantity

| Parameter | Value | | Parameter | Value |
|:----------|------:|---|:----------|------:|
| Price | $5.00 | | Mean demand | 300 |
| Cost | $2.00 | | Std. dev. | 50 |
| Salvage | $0.50 | | Distribution | Normal |
| Shortage penalty | $1.00 | | | |

**Costs:**
- Understocking: Cu = $4.00 (lost margin $3 + goodwill $1)
- Overstocking: Co = $1.50 (cost $2 − salvage $0.50)

**Calculation:**
$$CR = \frac{4.00}{5.50} = 0.727 \quad \Rightarrow \quad z = 0.60 \quad \Rightarrow \quad Q^* = 300 + 0.60(50) = 331$$

**Goodwill impact:** Without goodwill effects, Q* = 313. The shortage penalty and donation benefit push optimal quantity up by +18 units.

---

## 2. Risk Analysis

| Risk | Probability | Cost | Example |
|:-----|:-----------:|-----:|:--------|
| Understocking | 27% | $4/unit | D=350 → 19 short → $76 loss |
| Overstocking | 73% | $1.50/unit | D=250 → 81 excess → $122 loss |

**Key insight:** Understocking is 2.67× more costly. Optimal quantity accepts 27% stockout risk because excess can be donated; stockouts lose customers.

**Mitigation strategies:**

| Strategy | Impact |
|:---------|:-------|
| Pre-orders (5-10% discount) | Reduces σ by ~20% |
| Dynamic batching | Cuts overstock risk ~40% |
| Product flexibility (cake pops) | Increases salvage to ~$1 |

---

## 3. Sensitivity Analysis

| Scenario | Q* | Profit | Δ Profit |
|:---------|---:|-------:|---------:|
| Base case | 331 | $809 | — |
| Price → $6 | 337 | $1,101 | +36% |
| Cost → $2.50 | 317 | $647 | −20% |
| Both | 325 | $936 | +16% |

**Key insight:** Profit is more sensitive to cost increases than price increases. Prioritize cost control; test pricing power carefully.

---

## 4. Societal Impact

| Metric | Daily | Monthly |
|:-------|------:|--------:|
| Donated | 39 | 1,200 |
| Waste diverted | 3 lbs | 120 lbs |

**Triple bottom line:** Food security for community, reduced landfill waste, brand differentiation through authentic social responsibility.

**Enhancement ideas:** Buy-one-give-one, local sourcing, rescue pricing near close.

---

## 5. Recommendations

| # | Action |
|:-:|:-------|
| 1 | Produce 331 cupcakes daily |
| 2 | Implement pre-order system |
| 3 | Test pricing at $5.50–$6.00 |
| 4 | Prioritize cost control |
| 5 | Formalize donation program |
| 6 | Track demand data to validate assumptions |

---

## Appendix: Verification

| Scenario | Q* | E[Sales] | E[Left] | E[Short] | Profit |
|:---------|---:|---------:|--------:|---------:|-------:|
| Base | 331 | 292 | 39 | 8 | $809 |
| Price↑ | 337 | 293 | 44 | 7 | $1,101 |
| Cost↑ | 317 | 288 | 29 | 12 | $647 |
| Both | 325 | 290 | 35 | 10 | $936 |

*All calculations use standard normal loss function.*
