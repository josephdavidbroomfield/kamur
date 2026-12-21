# Kamur Cerebro review (21 Dec 2026)

**Source:** Joe's Helium 10 multi-ASIN Cerebro export, `US_AMAZON_cerebro_B0HCRMLBC8_2026-12-21.csv`. It has 15,408 keywords. "Position (Rank)" is Kamur's organic rank, and there is one rank column per competitor.

**Data:** `data/helium10-2026-12-21/cerebro-B0HCRMLBC8-multi-asin.csv`. Every number below comes from the CSV unless another source is named. Key figures (big four volumes, bids, CPR, click share, Kamur's ranks) re-checked by script on 21 Dec.

**What the labels mean:**
- ✅ means read directly from the export.
- ≈ means a Helium 10 model estimate (volume, Keyword Sales, suggested bids) or my own derivation.

## 1. The six competitor ASINs

| ASIN | Product | Source |
|---|---|---|
| B0041OOPK2 | Nutramax **Dasuquin** with MSM, small/medium dogs, soft chews, 84 ct, $49.99 | public page, 18 Dec; Sophie Hub research |
| B0C1HG6XC8 | **Wuffes**, $38.95 | Sophie Hub research data |
| B07218JGWH | **Cosequin**, $26.97 | Sophie Hub research data; pack size not checked |
| B0FBBQKVYL | **Chew + Heal**, $24.99, 60 ct | notes/strategy-points.md |
| B0F74GDTYK | **YUMA'S**, $23.99 | Sophie Hub research data |
| B0GCNVN2HX | **Petsology**, $21.59 | Sophie Hub research data |

## 2. Where Kamur ranks organically ✅

Kamur ranks on **111 of 15,408 keywords**. None of those ranks is in the top 50.

- Only 2 rank between 51 and 100: "km supplement" (122 a month) at 67, and a zero-volume term at 95.
- 95 of the 111 rank 200 or worse.
- A 0 in the export means not ranked. The deepest rank recorded is 305, so Cerebro tracks to about 306.
- Kamur is not ranked at all on any of the top 30 generic dog joint searches. The one exception is "glucosamine chondroitin dogs" (861 a month), at rank 268.
- All six competitors rank on most main terms. For example:
  - "joint supplement for dogs": YUMA'S 8, Wuffes 35, Petsology 50.
  - "glucosamine for dogs": Petsology 2, Dasuquin 13.

The best Kamur ranks on relevant terms (all low):

| Keyword | Volume/mo | Kamur rank |
|---|---|---|
| glucosamine chondroitin dogs | 861 | 268 |
| joint and hip support for dogs | 736 | 283 |
| hip and joint soft chews for dogs | 593 | 276 |
| glucosamine chondroitin msm for dogs | 292 | 231 |

**"kamur" itself:** Helium 10 shows a volume of 0 (≈). Search Query Performance shows real searches (27 clicks in one window), so Helium 10 under-counts tiny brand terms.

## 3. Relevance filter (what fits Kamur)

**Rule:** the keyword names a dog (dog, canine, puppy, pet, k9) and a joint need (joint, hip, glucosamine, chondroitin, MSM, mobility, arthritis, cartilage). That gives **1,306 keywords, about 377k searches a month**.

Split of those 1,306:

| Group | Keywords | Volume/mo ≈ | Why |
|---|---|---|---|
| **Generic, fits Kamur** | 811 | 188.6k | Chew or supplement intent |
| Competitor brands | 243 | 137.4k | Kept in their own list (section 6) |
| Product form or item doesn't fit | 215 | 39.8k | See the negatives in section 7 |
| Large breed (generic) | 34 | 10.8k | Kamur says "small and medium breed dogs" |
| Spanish | 3 | 0.6k | Listing is English only |

Notes on the groups:
- **Doesn't fit** covers braces, beds, toys, heating pads, liquids, powders, oils, hemp/CBD, treat chips and jerky, cats and horses.
- **Large breed:** 63 keywords and 19.3k searches a month if brand terms are counted too.
- **Medicine intent:** 83 of the generic keywords are about medicine or pain relief ("arthritis medicine for dogs" and similar), about 11.8k a month. They are lower fit because Kamur can't claim pain relief.
- **Small or medium breed:** 32 generic keywords, about 4.0k a month. They match Kamur's own claim.
- **Senior:** 62 generic keywords, about 7.6k a month.
- Another 2,198 joint keywords with no dog word carry about 721k a month (≈). They are mostly human searches such as "glucosamine chondroitin" and "msm powder".

## 4. Main generic terms ≈

- **Bid** is Helium 10's suggested bid, with its low and high in brackets.
- **Sales/vol** is Keyword Sales ÷ Search Volume: purchases per search, a Helium 10 estimate. It is not a conversion rate per click.
- **Top-3 click %** is ABA Total Click Share (see section 5).

| Keyword | Vol/mo | Sales/vol | Top-3 click % | Bid | Ads running | Competitors ranking (best) |
|---|---|---|---|---|---|---|
| joint supplement for dogs | 21,304 | 4.6% | 28.8 | $5.07 (3.37–7.80) | 112 | YUMA'S 8, Wuffes 35 |
| glucosamine for dogs | 17,851 | 5.7% | 29.9 | $5.20 (3.62–8.27) | 135 | Petsology 2, Dasuquin 13 |
| dog joint supplement | 16,315 | 5.0% | 33.3 | $5.77 (3.45–8.87) | 88 | YUMA'S 19, Wuffes 20 |
| hip and joint supplement dogs | 16,308 | 4.7% | 26.6 | $5.49 (3.71–8.32) | 106 | Dasuquin 13, YUMA'S 17 |
| dog hip and joint supplement | 8,311 | 5.0% | 32.5 | $6.25 (3.98–9.58) | 132 | YUMA'S 6, Dasuquin 11 |
| glucosamine chondroitin for dogs | 4,897 | 5.1% | 36.3 | $5.39 (3.51–8.02) | 115 | Petsology 4, Dasuquin 11 |
| hip and joint chews for dogs | 3,690 | 4.3% | 34.2 | $5.52 (3.73–8.06) | 105 | YUMA'S 26, Cosequin 35 |
| dog glucosamine | 3,551 | 5.1% | 31.3 | $5.80 (4.00–8.32) | 111 | Petsology 2, YUMA'S 10 |
| dog joint and hip supplement | 2,754 | 4.6% | 37.8 | $6.53 (4.21–10.03) | 90 | Wuffes 5, YUMA'S 15 |
| dog arthritis supplement | 2,704 | 3.8% | 28.3 | $5.89 (4.09–9.73) | 99 | Petsology 7, Wuffes 16 |
| **dog joint supplement small breed** | 1,704 | 4.7% | 43.4 | $5.52 (4.12–9.29) | 67 | Dasuquin 29, YUMA'S 30 |
| hip and joint for dogs | 1,704 | 3.1% | 24.1 | $5.31 (3.42–7.38) | 148 | Dasuquin 13, Petsology 17 |
| dog hip and joint chews | 1,558 | 4.7% | 37.8 | $6.33 (4.06–8.37) | 105 | YUMA'S 18, Wuffes 36 |
| dog joint chews | 968 | 4.2% | 37.6 | $6.68 (4.51–10.14) | 98 | Dasuquin 9, YUMA'S 18 |
| glucosamine for dogs senior | 943 | 4.5% | 31.8 | $5.44 (3.93–8.10) | 110 | Petsology 2, Cosequin 7 |

**Bid level ≈:**
- 154 of the generic, fitting keywords have a Helium 10 bid. Their **median suggested bid is $6.14**, or **$5.75** weighted by volume.
- Only **1 keyword** is at or below the **$1.30 break-even click**: "arthritis cream for dogs", 107 a month at $1.08, and it doesn't fit.
- **No relevant keyword has a bid under $3 with 300+ searches a month.** The cheapest relevant terms are treat-style:

| Keyword | Vol/mo | Bid |
|---|---|---|
| functional dog treats joint support | 325 | $3.48 |
| hip and joint dog treats | 761 | $3.85 |
| dog joint health treats | 1,701 | $3.98 |
| joint treats for dogs | 793 | $4.35 |

Their sales per search are low (1.8–2.8%).

**Compared with Amazon's console:**
- Amazon's suggested bids for Kamur's exact keywords are higher, at $7.95–11.62.
- The auto suggestions (close $2.14, loose $2.50) are the only route near $2.
- Both are still above the $1.30 break-even.

**Effort to reach page 1 ≈:** Helium 10's CPR (sales over 8 days to reach page 1) is:
- 53 for "joint supplement for dogs"
- 51 for "glucosamine for dogs"
- 45 for "dog joint supplement"
- 26 for "dog joint supplement small breed"
- 8 for most long-tail terms

**Kamur's old exact keyword "hip and joint supplement for dogs":** Helium 10 shows only 375 a month for this exact wording. But the Ads search-term report shows Amazon matched "hip and joint supplement dogs" (16,308 a month) to it ($6.30 in 65 days). So the "for" variant does reach the big term.

## 5. Market conversion

**H10 estimate ≈:** about **4–6% of searches end in a purchase** on the main generic terms. This is Keyword Sales ÷ Search Volume, so it is per search, not per click.

**Search Query Performance (already in the projection doc):** the market converts **22–27% of clicks** on these terms. The two figures fit together, because most searches don't end in a click on any one product.

**What the ABA columns mean (from Helium 10's own definition as I recall it; not re-checked today):**
- ABA Total Click Share is the combined share of clicks that the top 3 clicked products take for a keyword, from Amazon Brand Analytics.
- ABA Total Conv. Share is the same for conversions.

What that shows for Kamur:
- On the main generic terms the top 3 take only **27–38% of clicks**. Two-thirds of clicks go elsewhere, so the terms are open to a newcomer.
- On brand terms the top 3 take 46–95% (section 6). Those shoppers are mostly buying that brand.

## 6. Competitor-brand terms ≈

This counts brand + joint keywords plus the brand's bare name.

| Brand | Keywords | Vol/mo | Top term (vol, bid) | Top-3 click % on top term | Kamur per chew vs theirs |
|---|---|---|---|---|---|
| Cosequin | 37 (+ head term) | 23.9k + "cosequin for dogs" 61.8k | cosequin for dogs (61,776, $3.78) | 66.2 | depends on form: tablets ~$0.25 (Kamur dearer), soft chews $0.45 (Kamur cheaper); this ASIN's pack not checked |
| Wuffes | 49 | 45.3k | wuffes joint chews for dogs (14,829, $5.50) | 72.3 | **Kamur cheaper** ($0.42 vs $0.65) |
| Dasuquin | 50 | 34.8k | dasuquin (17,843, $4.83); "dasuquin for large dogs" 25,011 | 46.0 | **Kamur cheaper** ($0.42 vs $0.60) |
| Dog is Human | 17 | 76.2k | dog is human (65,965, $3.49) | 38.2 | not compared |
| Pawfy | 12 | 33.6k | pawfy (20,658, $4.66) | 49.2 | not compared |
| Zesty Paws | 29 | 27.7k | zesty paws (16,308, $3.26) | 35.9 | not compared |
| Native Pet | 10 | 25.1k | native pet (21,308, $2.99) | 33.5 | not compared |
| Vet IQ | 21 | 14.2k | vet iq hip and joint chews for dogs (4,901, $4.55) | 95.0 | not compared |
| Freedom Joint Drops | 18 | 12.6k | freedom joint drops for dogs (4,908, $4.51) | 88.0 | liquid, not like for like |
| Movoflex | 6 | 10.6k | movoflex joint support for dogs (6,011, $6.82) | 82.0 | not compared |
| Chew + Heal | 2 | 0.95k | chew and heal (715, $2.71) | 30.0 | same ($24.99, 60 ct) |
| Petsology | 2 | 0.4k | petsology (393, $3.19) | – | Kamur ~4× dearer |
| YUMA'S | – | – | "yuma" 1,829 is ambiguous (also a place) | – | Kamur ~4× dearer |

- The per-chew figures come from notes/strategy-points.md.
- Brand head terms such as "dog is human", "pawfy" and "zesty paws" include products other than joint supplements.
- "iron paws for dogs" (100,547 a month, 90% to the top 3) looks like a dog multivitamin from its keyword variants. It is not a joint brand; Wuffes ranks 41 on it.

## 7. Negatives seen in the pool ✅

These are dog + joint keywords that don't fit Kamur:

| Phrase | Keywords | Vol/mo | Example |
|---|---|---|---|
| brace / stabilizer / harness | 20 | 12.1k | dog hip brace 1,829 |
| chips / jerky | 4 | 6.5k | chicken chips dog treats 4,179 |
| liquid | 47 | 5.0k | liquid glucosamine for dogs 947 |
| toy | 5 | 3.8k | joint dog toy 1,436 |
| heating pad | 3 | 2.6k | dog heating pad for arthritis 1,829 |
| powder | 30 | 2.2k | joint powder for dogs 443 |
| hemp / cbd | 31 | 2.1k | dog hemp hip and joint supplement 629 |
| bed | 4 | 2.0k | dog bed for older dogs with joint pain 968 |
| oil | 19 | 1.1k | fish oil for dogs joint health 890 |
| mobility aid | 5 | 1.1k | dog mobility aids 647 |
| food | 8 | 0.5k | dog food glucosamine 209 |

Also: cat, horse and human terms (e.g. "glucosamine for cats" 1,436, "msm for horses" 2,347). Kamur's past auto search terms were all relevant, so these are precautions for auto and broad campaigns, not waste to cut.

## What this means for the plan (recommendations only)

1. **Every relevant generic search costs $3.50–7 a click in Helium 10 and $8–12 in Amazon's console.** That is 3–9× the $1.30 break-even. Ranking on generic searches is a launch investment, not profitable spend, in line with the Launch stage. Any lower bid falls back to the low-placement pattern of the past campaigns.
2. **Small-dog terms fit Kamur's 'small and medium breed' claim.** Added to slide 21: 'joint supplement for small dogs' (743 a month, Amazon's suggested bid $4.99 on 21 Dec, the lowest of the candidates, CPR 11). 'dog joint supplement small breed' is bigger (1,704) but Amazon suggests $12.58 (Helium 10 $5.52), so later. The big four stay as one capped test ('joint supplement for dogs'), as on slide 21.
3. **Product targeting:** the plan on slide 21 targets Dasuquin, Cosequin **soft chews** ($0.45 a chew, so Kamur is cheaper) and Chew + Heal. Cosequin tablets (~$0.25 a chew) and the budget tubs (Petsology, YUMA'S, about 4× cheaper per chew) don't fit. Wuffes fits on price ($0.65 a chew) but Amazon suggests $6.31 for its page, so later. Brand head-term keywords are cheaper ($3.49–4.83) but those shoppers mostly buy the brand (46–95% of clicks to the top 3).
4. **Negatives for auto and broad:** braces, beds, toys, heating pads, liquid, powder, oil, hemp/CBD, chips/jerky, cat, horse.
5. **Hold on large-breed terms** (about 10.8k a month generic) until Juan confirms the dose by weight.
6. **Add a 'kamur' exact keyword** for brand defence. Helium 10 shows no volume, but Search Query Performance shows real searches.


## Added to the deck (21 Dec)

- Slide 21: 'joint supplement for small dogs' row (0.7k, $4.99) and a keyword-check paragraph in the notes (ranks, page-1 effort, bids, click share, negatives).
- Not changed: the projection (slide 20), pending Joe's decision.
