# Supply Chain Delay Analysis — Findings

**Author:** Rafael Cruz-Camacho  
**Date:** June 2026  
**Dataset:** DataCo Smart Supply Chain — 180,519 orders across global markets

---

## Key Findings

### 1. Overall Delay Rate
- **57.3%** of shipments (103,400 out of 180,519) arrived later than the scheduled delivery window.
- This is a systemic issue, not an outlier problem — more than half of all orders are late.

### 2. Shipping Mode Performance (biggest finding)
| Shipping Mode   | Total Orders | Late Orders | Delay Rate |
|----------------|-------------|------------|-----------|
| First Class     | 27,814       | 27,814      | **100.0%** |
| Second Class    | 35,216       | 28,078      | **79.7%**  |
| Same Day        | 9,737        | 4,657       | 47.8%      |
| Standard Class  | 107,752      | 42,851      | 39.8%      |

**Key insight:** First Class and Second Class are the worst performers despite being premium options.
Standard Class — the cheapest mode — actually has the lowest delay rate at 39.8%.

### 3. Top Delayed Product Categories
- Golf Bags & Carts (68.9%), Lacrosse (62.1%), Cameras (62.0%), Pet Supplies (61.4%) top the list.
- Sports/fitness and electronics categories are disproportionately delayed.

### 4. Regional Patterns
- **Central Africa** has the highest delay rate (60.7%), followed by Western Europe and South Asia (both 58.5%).
- **Canada** has the lowest delay rate at 51.9% — still high, but the best-performing region.
- Delay rates are remarkably consistent across regions (51–61%), suggesting the problem is in the shipping mode selection process, not geography.

### 5. Average Delay Severity (late shipments only)
- Second Class orders that are late are delayed by an average of **2.5 days**
- Standard Class: 1.5 days late on average
- First Class & Same Day: 1.0 day late on average

---

## Recommendations

1. **Investigate First Class shipping immediately** — a 100% delay rate is not a shipping problem, it's a data/process problem. Either the scheduled windows are set incorrectly, or there is a systemic routing failure for this mode.

2. **Deprioritize Second Class for time-sensitive orders** — 79.7% delay rate with an avg 2.5 days late makes it the worst value option. Standard Class delivers more reliably at lower cost.

3. **Audit product routing for high-delay categories** — Golf, sporting goods, cameras, and pet supplies show delay rates 5–10 points above average. These categories may benefit from dedicated fulfillment lanes or adjusted delivery promises to customers.

---

## Dashboard
*[Add Tableau Public link here after publishing]*
