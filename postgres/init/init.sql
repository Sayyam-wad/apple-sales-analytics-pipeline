CREATE TABLE IF NOT EXISTS raw_delhi_sales (
    transaction_line_id VARCHAR(50) PRIMARY KEY,
    transaction_id VARCHAR(50),
    transaction_date DATE,
    city VARCHAR(50),
    customer_id VARCHAR(50),
    customer_name VARCHAR(255),
    age INTEGER,
    gender VARCHAR(20),
    address TEXT,
    product_id VARCHAR(50),
    product_name VARCHAR(255),
    category VARCHAR(100),
    quantity INTEGER,
    unit_price NUMERIC(12, 2),
    total_amount NUMERIC(12, 2)
);

CREATE TABLE IF NOT EXISTS raw_noida_sales (
    transaction_line_id VARCHAR(50) PRIMARY KEY,
    transaction_id VARCHAR(50),
    transaction_date DATE,
    city VARCHAR(50),
    customer_id VARCHAR(50),
    customer_name VARCHAR(255),
    age INTEGER,
    gender VARCHAR(20),
    address TEXT,
    product_id VARCHAR(50),
    product_name VARCHAR(255),
    category VARCHAR(100),
    quantity INTEGER,
    unit_price NUMERIC(12, 2),
    total_amount NUMERIC(12, 2)
);

CREATE TABLE IF NOT EXISTS raw_pune_sales (
    transaction_line_id VARCHAR(50) PRIMARY KEY,
    transaction_id VARCHAR(50),
    transaction_date DATE,
    city VARCHAR(50),
    customer_id VARCHAR(50),
    customer_name VARCHAR(255),
    age INTEGER,
    gender VARCHAR(20),
    address TEXT,
    product_id VARCHAR(50),
    product_name VARCHAR(255),
    category VARCHAR(100),
    quantity INTEGER,
    unit_price NUMERIC(12, 2),
    total_amount NUMERIC(12, 2)
);

CREATE TABLE IF NOT EXISTS raw_hyderabad_sales (
    transaction_line_id VARCHAR(50) PRIMARY KEY,
    transaction_id VARCHAR(50),
    transaction_date DATE,
    city VARCHAR(50),
    customer_id VARCHAR(50),
    customer_name VARCHAR(255),
    age INTEGER,
    gender VARCHAR(20),
    address TEXT,
    product_id VARCHAR(50),
    product_name VARCHAR(255),
    category VARCHAR(100),
    quantity INTEGER,
    unit_price NUMERIC(12, 2),
    total_amount NUMERIC(12, 2)
);
