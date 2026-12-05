sales = LOAD 'sales.csv' USING PigStorage(',')
    AS (product_id:int, product_name:chararray, amount:int);

filtered_sales = FILTER sales BY amount > 10000;

DUMP filtered_sales;
