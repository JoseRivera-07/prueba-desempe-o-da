


-- DIMENSION TIEMPO
CREATE TABLE dim_tiempo (
    date_key INTEGER PRIMARY KEY,
    fecha DATE,
    mes INTEGER,
    trimestre INTEGER,
    anio INTEGER
);


-- DIMENSION PRODUCTO
CREATE TABLE dim_producto (
    product_key INTEGER PRIMARY KEY,
    product_code VARCHAR(50),
    product_line VARCHAR(100),
    msrp NUMERIC(10,2)
);


-- DIMENSION CLIENTE
CREATE TABLE dim_cliente (
    customer_key INTEGER PRIMARY KEY,
    customer_name VARCHAR(150),
    deal_size VARCHAR(50)
);


-- DIMENSION UBICACIÓN
CREATE TABLE dim_ubicacion (
    location_key INTEGER PRIMARY KEY,
    city VARCHAR(100),
    state VARCHAR(100),
    country VARCHAR(100),
    territory VARCHAR(100)
);

-- TABLA DE HECHOS
CREATE TABLE fact_ventas (
    fact_id SERIAL PRIMARY KEY,
    date_key INTEGER,
    product_key INTEGER,
    customer_key INTEGER,
    location_key INTEGER,
    sales NUMERIC(12,2),
    quantity_ordered INTEGER,
    price_each NUMERIC(10,2),
    
    CONSTRAINT fk_fecha
        FOREIGN KEY (date_key)
        REFERENCES dim_tiempo(date_key),

    CONSTRAINT fk_producto
        FOREIGN KEY (product_key)
        REFERENCES dim_producto(product_key),

    CONSTRAINT fk_cliente
        FOREIGN KEY (customer_key)
        REFERENCES dim_cliente(customer_key),

    CONSTRAINT fk_ubicacion
        FOREIGN KEY (location_key)
        REFERENCES dim_ubicacion(location_key)

);
