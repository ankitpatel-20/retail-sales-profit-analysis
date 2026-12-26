-- Rebuild only the local analytical tables.
PRAGMA foreign_keys = ON;
DROP VIEW IF EXISTS retail;
DROP TABLE IF EXISTS lines;
DROP TABLE IF EXISTS orders;
DROP TABLE IF EXISTS products;
CREATE TABLE orders(order_id INTEGER PRIMARY KEY, date TEXT NOT NULL,
 channel TEXT CHECK(channel IN ('Online','Offline')), territory TEXT NOT NULL);
CREATE TABLE products(sku INTEGER PRIMARY KEY, product TEXT, category TEXT, subcategory TEXT);
CREATE TABLE lines(line_id INTEGER PRIMARY KEY, order_id INTEGER REFERENCES orders,
 sku INTEGER REFERENCES products, units INTEGER CHECK(units>0), price REAL,
 discount REAL CHECK(discount BETWEEN 0 AND 1), standard REAL, estimated INTEGER, sales REAL, profit REAL);
CREATE INDEX by_order ON lines(order_id);
CREATE VIEW retail AS SELECT * FROM lines JOIN orders USING(order_id) JOIN products USING(sku);
