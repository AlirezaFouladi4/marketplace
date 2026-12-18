
BEGIN;

CREATE TABLE carts (
    id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    user_id BIGINT NOT NULL UNIQUE
        REFERENCES users(id) ON DELETE CASCADE,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE cart_items (
    id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    cart_id BIGINT NOT NULL
        REFERENCES carts(id) ON DELETE CASCADE,
    product_id BIGINT NOT NULL
        REFERENCES products(id) ON DELETE CASCADE,
    quantity INTEGER NOT NULL
        CHECK (quantity > 0 AND quantity <= 1000),
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    UNIQUE (cart_id, product_id)
);

CREATE TABLE wallets (
    id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    user_id BIGINT NOT NULL UNIQUE
        REFERENCES users(id) ON DELETE CASCADE,
    balance NUMERIC(12,2) NOT NULL DEFAULT 0
        CHECK (balance >= 0),
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE wallet_transactions (
    id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    wallet_id BIGINT NOT NULL
        REFERENCES wallets(id) ON DELETE CASCADE,
    order_id BIGINT
        REFERENCES orders(id) ON DELETE SET NULL,
    transaction_type VARCHAR(20) NOT NULL
        CHECK (
            transaction_type IN (
                'deposit',
                'payment',
                'refund'
            )
        ),
    amount NUMERIC(12,2) NOT NULL
        CHECK (amount > 0),
    balance_after NUMERIC(12,2) NOT NULL
        CHECK (balance_after >= 0),
    description VARCHAR(255),
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

ALTER TABLE orders
ADD COLUMN payment_method VARCHAR(20)
CHECK (
    payment_method IN ('wallet', 'gateway', 'hybrid')
);

ALTER TABLE orders
ADD COLUMN payment_status VARCHAR(20) NOT NULL DEFAULT 'pending'
CHECK (
    payment_status IN (
        'pending',
        'paid',
        'failed',
        'refunded'
    )
);

ALTER TABLE orders
ADD COLUMN wallet_amount NUMERIC(12,2) NOT NULL DEFAULT 0
CHECK (wallet_amount >= 0);

ALTER TABLE orders
ADD COLUMN gateway_amount NUMERIC(12,2) NOT NULL DEFAULT 0
CHECK (gateway_amount >= 0);

CREATE INDEX idx_cart_items_cart_id
ON cart_items(cart_id);

CREATE INDEX idx_wallet_transactions_wallet_id
ON wallet_transactions(wallet_id);

CREATE INDEX idx_wallet_transactions_order_id
ON wallet_transactions(order_id);

CREATE INDEX idx_orders_payment_status
ON orders(payment_status);

COMMIT;
