# Source and field guide

Microsoft's [AdventureWorks OLTP installation files](https://github.com/microsoft/sql-server-samples/tree/master/samples/databases/adventure-works/oltp-install-script) represent a fictional bicycle company. Seven headerless tab-separated files are preserved in [raw](../data/raw). The [Microsoft MIT notice](../data/raw/license.txt) accompanies these files. [Source profile](source_profile.csv) identifies the frozen copies by digest. The upstream master branch can change. Column positions below are one-based. See Microsoft's [installation DDL](https://github.com/microsoft/sql-server-samples/blob/master/samples/databases/adventure-works/oltp-install-script/instawdb.sql) for fields outside this analysis.

|File|Selected source columns in file order and type|Purpose|
|---|---|---|
|SalesOrderHeader|1 SalesOrderID integer, 3 OrderDate datetime, 6 Status integer, 7 OnlineOrderFlag bit, 13 TerritoryID integer, 20 SubTotal decimal|Date, shipment status, channel, region and sales control|
|SalesOrderDetail|1 SalesOrderID, 2 SalesOrderDetailID, 4 OrderQty, 5 ProductID all integers, 7 UnitPrice, 8 UnitPriceDiscount, 9 LineTotal all decimals|One item line in a shipment order|
|Product|1 ProductID integer, 2 Name text, 19 ProductSubcategoryID nullable integer|SKU lookup|
|ProductSubcategory|1 ProductSubcategoryID and 2 ProductCategoryID integers, 3 Name text|Product hierarchy|
|ProductCategory|1 ProductCategoryID integer, 2 Name text|Department label|
|SalesTerritory|1 TerritoryID integer, 2 Name text|Sales territory|
|ProductCostHistory|1 ProductID integer, 2 StartDate datetime, 3 EndDate nullable datetime, 4 StandardCost decimal|Effective unit cost intervals|

## Analytical model

The flat CSV and SQLite view retail have the same fields by name. Orders and products each have a one-to-many relationship with lines. Product and territory descriptions are snapshot labels. A SKU is a product identifier.

|Table|Fields and SQLite types|Meaning|
|---|---|---|
|orders|order_id INTEGER, date TEXT, channel TEXT, territory TEXT|Distinct order, ISO order day, Online if flag 1 or Offline if 0, territory name|
|products|sku INTEGER, product TEXT, category TEXT, subcategory TEXT|Product key, name and hierarchy|
|lines|line_id INTEGER, order_id INTEGER, sku INTEGER, units INTEGER|Unique line and two foreign keys, quantity sold|
|lines|price REAL, discount REAL, standard REAL, estimated INTEGER|Unit sale price before line discount, discount fraction, unit standard cost, 1 if cost carried forward|
|lines|sales REAL, profit REAL|Discounted line value and estimated gross profit in assumed USD|

Net sales = sum of quantity × price × (1 − discount), before tax and freight. Estimated gross profit = sales less quantity × applicable standard cost, summed across lines. Gross margin = total profit divided by total sales, expressed as a percentage. Average order value = sales divided by distinct orders. Units = sum of quantities. Sales growth = change in annual sales divided by previous annual sales. Count each order once per selected group. Group counts overlap when a basket spans categories or discount types.

The extracts do not establish a common currency explicitly. Dollar formatting assumes reporting USD with no further currency conversion. There is no adjustment for returns, selling expenses or overhead. Costs are standards, not observed expenses. The online flag does not identify individual store types. The raw sample includes fictional transaction references. Personal, account and payment fields are excluded from all analytical outputs.
