# Pricing review | Management brief

**Review offline bike deals first.** Bikes made $10.52M in gross profit across channels. Online bike profit of $11.51M absorbed an offline loss of $986,512. The [channel split](mix.csv) changes the recommendation from a general category review to an investigation of offline pricing and cost.

![Category margins by channel](channel_margin.png)

Components have no online observations. Bars represent aggregate margins. Standard costs approximate cost of goods sold. All dollar amounts assume USD.

## What the evidence supports

|Business question|Answer and calculation file|
|---|---|
|1. What did the business sell?|[31,465 orders and 274,914 units](totals.csv) yielded $109.85M sales and $12.56M estimated gross profit.|
|2. How large was the average order?|[Sales per distinct order](totals.csv) were $3,491.07.|
|3. Did growth improve margins?|[2023 to 2024](years.csv) sales grew 38.18% and margin rose from 9.33% to 9.63%. Both years cover January through December.|
|4. Is the final drop comparable?|[June 2025](monthly.csv) ends June 29. The [offline view](../screenshots/view2.png) ends April 30. Verify feed coverage before attributing the decline to demand.|
|5. Which category earned most gross profit?|[Bikes](categories.csv) led with $10.52M. Clothing contributed least at $369,906.|
|6. Which category earned most per sales dollar?|[Accessories](categories.csv) earned 49.88% margin on only $1.27M of sales. Components had the lowest category margin at 8.76%.|
|7. Which channel needs attention?|[Offline](channels.csv) produced $80.49M in sales with 0.59% margin. Online earned 41.15% on $29.36M.|
|8. What explains the offline total arithmetically?|[Offline bikes](mix.csv) lost $986,512 while components earned $1.03M. Clothing and accessories contributed smaller positive amounts.|
|9. Which territory earned most?|[Australia](territories.csv) generated $3.58M of gross profit. Northeast earned $80,153 at 1.16% margin. Compare channel mix before judging teams.|
|10. Which bike product led profit?|[Mountain-200 Black, 38](ranked.csv) earned $872,822.|
|11. Which product lost most?|[Touring-1000 Yellow, 60](losses.csv) lost $132,746. Check contract prices against costs and quantities.|
|12. Are discounts associated with losses?|[3,282 discounted lines](discounts.csv) lost $1.83M. [Line discount and profit](correlations.csv) have Pearson r = −0.398. All discounted lines were offline in the [notebook](../notebooks/Retail.ipynb).|
|13. Do expired costs overturn the headline?|[Excluding those lines](cost_check.csv) leaves $12.55M profit and 11.43% margin. Validate their costs before individual SKU decisions.|

## Recommended decisions

1. **Sales operations** should inspect loss-making bike contracts by SKU, quantity and effective cost. Verify rebates and deal terms outside this dataset. Test a margin approval rule on comparable deals, tracking gross profit, unit volume and acceptance rates.
2. **Merchandising** should pilot an accessory offer on eligible bike orders. Compare gross profit per basket and attachment rate with a holdout group. High historical margin alone cannot establish incremental demand.
3. **Finance** should confirm cost validity and source completeness before using the final months for forecasting. Discounts enter the sales calculation directly. Product mix and order size also vary, so this analysis cannot estimate the causal effect of changing discounts.

All results describe an AI-assisted analysis of a fictional Microsoft sample. Proposed tests have not been run.
