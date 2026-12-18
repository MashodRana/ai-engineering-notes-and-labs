# US Public EV Charging Landscape — Briefing for a 100-Car Sales Fleet

**Prepared by:** EV Fleet Research Analyst
**Scope:** Evaluation of public charging infrastructure characteristics relevant to a 100-vehicle sales fleet, assessed against company fleet policy.

---

## 1. Fleet Policy Criteria (from get_fleet_policy)

The fleet policy prioritizes vehicles with:
- **At least 300 miles of range**
- **DC fast charging (DCFC) support**
- **Strong safety ratings**
- **Predictable maintenance costs**
- Recommendations **above $60,000 require explicit justification**

Two of these criteria (300+ mi range, DCFC support) make the vehicle only as good as the public charging network it can use. The infrastructure evaluation below is organized around those criteria.

---

## 2. Current Public Charging Landscape (Web Research)

### Network scale and dominance
- **Tesla's Supercharger network remains the largest**: nearly **40,000 US fast-charging ports** — more than seven times the next-largest network — with ~70,000 connectors globally as of mid-2025.
- **NACS is now the de facto standard.** Tesla's Supercharger network is open to other automakers; Tesla's support page lists **21 automakers** whose vehicles can use its NACS ports. GM, Ford, Hyundai, BMW, Lucid, and others have adopted or gained access via NACS adapters.
- Roughly **12,000 Tesla stations / tens of thousands of ports** are accessible to non-Tesla EVs, making network access the single biggest differentiator for a mixed-brand fleet.

### Non-Tesla networks
- Competing CPOs (ChargePoint, Electrify America, EVgo, bp pulse, Pilot Flying J) are expanding but far smaller. Notable 2025–2026 developments:
  - **Pilot Flying J** crossed **309 DC fast-charging sites (1,323 stalls)** across 25 states — well suited to highway/travel corridors.
  - **Electrify America** announced **500 new hyper-fast (350 kW+) sites with NACS/J3400 ports** on major US highways.
  - **bp pulse** entered industry top-10 leaderboards; ~70 companies operate public chargers in the US, and consolidation continues.

### Reliability — the key risk factor
- **J.D. Power's 2025 US EVX Public Charging Study:** **14% of EV owners** visited a public charger but were unable to charge.
- Peer-reviewed analysis (Powell & Ciper, 2024): **Tesla's network shows materially higher reliability** than non-Tesla networks; consumer evidence suggests reliability problems occur in **more than one-third of sessions** on some non-Tesla networks.
- New federal rules require network operators to report **uptime statistics from 2025**, which will improve transparency going forward.

### Regulatory environment
- The **$5B NEVI program** was frozen by USDOT/FHWA in Feb 2025, with a partial thaw under interim final guidance (Aug 2025); FHWA had allocated **$3.3B to states**. Litigation followed; a federal judge ruled in Jan 2026.
- **Implication:** NEVI-funded corridor chargers remain uneven and slow to arrive; fleets should not plan operations around future government builds and should rely on commercially operated networks with proven coverage today.

---

## 3. Comparison Against Policy Criteria

| Policy criterion | Infrastructure implication | Landscape verdict |
|---|---|---|
| ≥300 mi range | Reduces dependence on public charging; long legs between charges become routine | Well supported: most DCFC-dense corridors allow 10–80% charges in ~20–30 min |
| **DC fast charging support** | Vehicle must charge on DCFC at rates comparable to Supercharger speeds | Satisfied by NACS-native or NACS-adapted vehicles; avoid CCS-only legacy setups without adapters |
| Strong safety ratings | Not infrastructure-dependent | Neutral |
| Predictable maintenance | Downtime caused by broken chargers undermines operational predictability | **Favor NACS/Tesla-access + depot charging** to minimize failed-session risk |
| <$60k unless justified | A capable NACS DCFC EV under $60k exists (e.g., Chevrolet Equinox EV, Tesla Model 3/Y tier) | Justification rarely needed if configured correctly |

**Key finding:** The characteristic that matters most for this fleet is **access to a high-reliability, high-density DCFC network — i.e., NACS/Supercharger-compatible charging** — because it simultaneously protects range usability (300-mi vehicles still need en-route fast charges on long sales routes) and predictable operating costs (fewer failed sessions, less schedule slack).

---

## 4. Recommendation

**Procure vehicles that are NACS-capable (native or adapter-supported) with ≥300 miles of range and DCFC capability, and pair them with modest depot/L2 charging at fleet facilities.**

Supporting rationale, mapped to policy:

1. **DC fast charging support + 300-mile range:** Select EVs with strong DCFC performance (peak ≥150 kW, ideally 350 kW capable). Combined with the ~40,000-port Supercharger network (open to 21 automakers) plus growing alternate networks (Pilot Flying J, Electrify America hyper-fast builds), route coverage is no longer the constraint it was pre-NACS.
2. **Predictable maintenance/operations:** The data strongly favors planning trips around the highest-reliability network available. With 14% of public-charging visits ending in failure (J.D. Power 2025) and >⅓ session-level reliability issues reported on weaker networks, restricting reliance to NACS-class chargers keeps sales staff scheduling predictable. Depot charging overnight further removes daily public-charging exposure.
3. **Cost discipline (<$60k):** Prior configurations force a choice between expensive long-range EVs and cheap-but-slow chargers. Today, mainstream NACS models meet both the range/DCFC criteria and stay near or under the $60k threshold, so no special budget justification should be required for most trims — verify per trim.
4. **Risk hedge:** Do not depend on NEVI corridor construction timing (frozen/litigated through 2025–2026); diversify each vehicle's membership/apps across at least two CPO networks so a single-network outage doesn't strand drivers.

**Action items:**
- Shortlist trims: ≥300 mi EPA range, NACS native or adapter bundled, DCFC ≥150 kW peak.
- Confirm pricing per trim against the $60k justification threshold before quoting leadership.
- Install L2 depot chargers at HQ/largest branches (target: full charge overnight) to make public charging exception-only.
- Re-run this analysis once mandatory 2025 CPO uptime statistics are published (expected early 2026 onward).

---

*Sources: web research on US charging networks (market-share/NACS rollout, network port counts, J.D. Power 2025 US EVX Public Charging Study, Powell & Ciper 2024 reliability study, NEVI program status reporting); fleet criteria from internal fleet policy tool.*