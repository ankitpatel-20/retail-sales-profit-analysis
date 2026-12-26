# A beginner’s guide

Start with the picture. Open dashboards/Retail.html. The first number tells you how much merchandise was sold after discounts. The next number estimates what remained after paying for the products. Gross margin tells you how much of each sales dollar remained. At 11.43%, that is about 11 cents per dollar before other expenses.

Select Offline in the full-period dropdown. Find Bikes in the lower left. Its red number means merchandise cost exceeded sales. Switch to Online. The same category now has a positive margin. That difference is the reason to investigate individual deals.

## Follow one purchase through the files

1. In the original data, the header describes the entire purchase. Detail rows list its products. Counting rows would overcount orders.
2. Python looks up each product's category and the standard cost in effect when it sold. It tests whether quantities, prices and discounts reproduce the recorded amount.
3. The cleaned file places everything needed for one product line on one row. The estimated flag records a historical cost gap. The quality report explains each exception.
4. SQLite stores orders and products separately so their descriptions need only appear once. SQL joins these tables and adds up amounts for each business question.
5. The notebook shows the calculations and a chart. Read its saved output without rerunning it on GitHub. The dashboard lets you explore the same data by period and channel.
6. Tests compare independently grouped numbers with SQL results. The management brief explains what to investigate next.

When presenting the project, disclose AI assistance. Explain the cost assumption, demonstrate the channel switch and describe how you would test a pricing change. Do not claim that the suggested actions have already improved sales.
