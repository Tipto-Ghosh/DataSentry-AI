-- init.sql: executed on first container startup
-- Create sample tables
CREATE TABLE customers (
    customer_id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(150) UNIQUE NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE employees (
    employee_id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    role VARCHAR(50),
    salary NUMERIC(12,2),
    status VARCHAR(20) DEFAULT 'active',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE products (
    product_id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    price NUMERIC(10,2) NOT NULL,
    category VARCHAR(50),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE orders (
    order_id SERIAL PRIMARY KEY,
    customer_id INT REFERENCES customers(customer_id),
    employee_id INT REFERENCES employees(employee_id),
    order_date DATE DEFAULT CURRENT_DATE,
    total_amount NUMERIC(12,2)
);

CREATE TABLE order_items (
    order_item_id SERIAL PRIMARY KEY,
    order_id INT REFERENCES orders(order_id),
    product_id INT REFERENCES products(product_id),
    quantity INT NOT NULL,
    unit_price NUMERIC(10,2) NOT NULL,
    line_total NUMERIC(12,2) GENERATED ALWAYS AS (quantity * unit_price) STORED
);

-- Insert some seed data
INSERT INTO customers (name, email) VALUES
    ('Alice Johnson', 'alice@example.com'),
    ('Bob Smith', 'bob@example.com'),
    ('Carol Lee', 'carol@example.com');

INSERT INTO employees (name, role, salary, status) VALUES
    ('Dave Admin', 'admin', 120000, 'active'),
    ('Eve Analyst', 'analyst', 90000, 'active');

INSERT INTO products (name, price, category) VALUES
    ('Widget A', 19.99, 'Widgets'),
    ('Gadget B', 49.95, 'Gadgets'),
    ('Thingamajig C', 5.50, 'Misc');

INSERT INTO orders (customer_id, employee_id, total_amount) VALUES
    (1, 1, 100.00),
    (2, 2, 75.00);

INSERT INTO order_items (order_id, product_id, quantity, unit_price) VALUES
    (1, 1, 2, 19.99),
    (1, 3, 5, 5.50),
    (2, 2, 1, 49.95);

-- Create roles for application access
CREATE ROLE app_readonly NOINHERIT LOGIN PASSWORD 'readonly';
CREATE ROLE app_admin_write NOINHERIT LOGIN PASSWORD 'adminwrite';

-- Grant SELECT on all tables to readonly role
GRANT CONNECT ON DATABASE datasentry TO app_readonly;
GRANT USAGE ON SCHEMA public TO app_readonly;
GRANT SELECT ON ALL TABLES IN SCHEMA public TO app_readonly;
ALTER DEFAULT PRIVILEGES IN SCHEMA public GRANT SELECT ON TABLES TO app_readonly;

-- Grant SELECT, UPDATE on all tables to admin_write role
GRANT CONNECT ON DATABASE datasentry TO app_admin_write;
GRANT USAGE ON SCHEMA public TO app_admin_write;
GRANT SELECT, UPDATE ON ALL TABLES IN SCHEMA public TO app_admin_write;
ALTER DEFAULT PRIVILEGES IN SCHEMA public GRANT SELECT, UPDATE ON TABLES TO app_admin_write;
