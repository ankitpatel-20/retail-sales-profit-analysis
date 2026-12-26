# Portfolio kit

## Resume entry

**Retail Sales & Profit Analysis | AI-assisted independent project**  
Python · Pandas · NumPy · SQLite · Plotly · Jupyter

- Used an AI-assisted workflow to reconcile 121,317 Microsoft AdventureWorks order lines against 31,465 shipped orders and assess historical cost coverage.
- Analyzed category, territory and channel profitability with 13 SQL queries and a nine-view interactive dashboard. Identified an estimated $986,512 offline bike loss in the fictional dataset and proposed a pricing review.

## LinkedIn announcement

Why would the most profitable category be the first one to investigate?

My AI-assisted retail analytics portfolio project explores that question using Microsoft's fictional AdventureWorks dataset. Bikes earned an estimated $10.52 million in gross profit overall. When I looked at the channel breakdown, offline bikes showed a loss of about $987,000.

The project includes a Python cleaning pipeline, SQLite queries, an executed notebook and an offline dashboard. One detail worth checking was the cost history. For 64 lines the recorded cost had expired, so the analysis flags the estimate and shows how the margin changes without those lines.

My next business question would be whether pricing terms or product mix explain the gap. What would you check first?

#DataAnalytics #SQL #Python #BusinessIntelligence

## Website card

**Retail Sales & Profit Analysis**  
Explore how online bike profits offset offline losses in a fictional retail dataset. This AI-assisted Python and SQL case study connects historical product costs to sales and checks whether missing costs change the conclusion.

[View dashboard screenshot](../screenshots/view0.png) · [Read the findings](brief.md)

## Twenty interview questions and answers

1. **What decision does this support?** It helps a sales manager decide which product and channel combination to review for weak margins.
2. **Why AdventureWorks?** Microsoft supplies related order, product and historical cost tables under an MIT notice. That supports a reproducible study of profitability.
3. **What does one row represent?** One order line for a product. It can contain multiple units.
4. **How do you count orders?** Count distinct order IDs in the selection. A basket with two categories appears in both category counts.
5. **How did you validate revenue?** Multiply units by price and one minus the discount fraction. Sum by order and compare with the header subtotal.
6. **Why exclude tax and freight?** The analysis isolates merchandise economics. Those header charges would change the definition and could be duplicated across lines.
7. **How is profit estimated?** Subtract quantity times the applicable standard product cost from discounted line sales. Operating costs are outside the sample analysis.
8. **Why use historical costs?** A current cost can distort earlier margins. The build matches order dates to inclusive cost intervals.
9. **What happens after a cost expires?** The last known cost is carried forward for 64 lines and flagged. Removing those lines leaves the rounded gross margin unchanged.
10. **How did you prevent duplicate joins?** The pipeline validates many-to-one dimension joins and checks that each line ID appears exactly once after the interval match.
11. **How did you treat outliers?** The IQR rule flags high line values. They reconcile to order subtotals, so the analysis retains them.
12. **Why use weighted margin?** Total profit divided by total sales gives each dollar equal weight. Averaging percentages would overweight small purchases.
13. **What is the database structure?** Each line links to one order and one product. A view joins their fields for reusable SQL.
14. **Where did you use window functions?** DENSE_RANK orders products by profit within categories. LAG gives the monthly sales value twelve rows earlier for the continuous sample.
15. **When is HAVING useful?** It filters aggregate results, such as products with negative total profit even if some individual lines made money.
16. **Which periods are comparable?** Calendar years 2023 and 2024 have full coverage. The first and last years are partial.
17. **What was the main finding?** Online bike profit more than offset an offline bike loss. The combined category result conceals that difference.
18. **Did discounts cause the loss?** That conclusion is unsupported. Discounts enter the sales calculation and vary with channel, product and deal size. A controlled pilot would help.
19. **How was the dashboard checked?** Chrome tests selected each of nine views and compared four displayed measures with SQLite. Screenshots show the default and offline states.
20. **What was the role of AI?** AI assisted with sourcing, implementation, documentation and testing. The raw files, calculations, SQL and executed notebook let a reviewer reproduce the analysis. This is a portfolio exercise without employer or client outcomes.
