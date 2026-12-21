ALTER TABLE products
ADD COLUMN sales_count BIGINT NOT NULL DEFAULT 0
CHECK (sales_count >= 0);

WITH sales AS (
    SELECT
        oi.product_id,
        SUM(oi.quantity)::BIGINT AS total_sold
    FROM order_items oi
    JOIN orders o ON o.id = oi.order_id
    WHERE
        o.payment_status = 'paid'
        AND o.status != 'cancelled'
        AND oi.product_id IS NOT NULL
    GROUP BY oi.product_id
)
UPDATE products p
SET sales_count = sales.total_sold
FROM sales
WHERE sales.product_id = p.id;

CREATE INDEX idx_products_sales_count_id
ON products (sales_count DESC, id DESC);
