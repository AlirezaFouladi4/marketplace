CREATE EXTENSION IF NOT EXISTS pg_trgm;

CREATE INDEX IF NOT EXISTS idx_products_vendor_id_id
ON products (vendor_id, id);

CREATE INDEX IF NOT EXISTS idx_products_price_id
ON products (price, id);

CREATE INDEX IF NOT EXISTS idx_vendors_city_trgm
ON vendors USING GIN (city gin_trgm_ops);

CREATE INDEX IF NOT EXISTS idx_products_name_trgm
ON products USING GIN (name gin_trgm_ops);

CREATE INDEX IF NOT EXISTS idx_products_description_trgm
ON products USING GIN (description gin_trgm_ops);
