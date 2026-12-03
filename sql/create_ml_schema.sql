
-- =====================================================
-- ML SCHEMA
-- Projeto: Brazilian E-Commerce Analytics
-- Objetivo: Armazenar datasets e estruturas de Machine Learning
-- =====================================================

CREATE SCHEMA IF NOT EXISTS ml;

COMMENT ON SCHEMA ml IS
'Schema destinado aos datasets, resultados e estruturas dos modelos de Machine Learning.';


-- =====================================================
-- ORDER DELAY DATASET
-- Objetivo: Dataset para previsão de atrasos
-- Granularidade: Uma linha por pedido
-- =====================================================

DROP TABLE IF EXISTS ml.order_delay_dataset;


CREATE TABLE ml.order_delay_dataset AS

WITH

-- -----------------------------------------------------
-- 1. Agregação dos itens por pedido
-- -----------------------------------------------------

items_agg AS (
    SELECT
        oi.order_id,

        COUNT(*) AS total_items,

        COUNT(DISTINCT oi.product_key) AS distinct_products,

        COUNT(DISTINCT oi.seller_key) AS distinct_sellers,

        SUM(oi.price) AS product_total,

        SUM(oi.freight_value) AS freight_total,

        AVG(p.product_weight_g) AS avg_product_weight_g,

        AVG(p.product_length_cm) AS avg_product_length_cm,

        AVG(p.product_height_cm) AS avg_product_height_cm,

        AVG(p.product_width_cm) AS avg_product_width_cm

    FROM gold.fact_order_items oi

    LEFT JOIN gold.dim_product p
        ON oi.product_key = p.product_key

    GROUP BY oi.order_id
),

-- -----------------------------------------------------
-- 2. Agregação dos pagamentos por pedido
-- -----------------------------------------------------

payments_agg AS (
    SELECT
        order_id,

        SUM(payment_value) AS payment_total,

        MAX(payment_installments) AS payment_installments_max,

        COUNT(*) AS payment_records,

        COUNT(DISTINCT payment_type_key) AS payment_type_count

    FROM gold.fact_payments

    GROUP BY order_id
)

-- -----------------------------------------------------
-- 3. Dataset final
-- -----------------------------------------------------

SELECT

    -- Identificação e data da compra
    f.order_id,

    f.order_purchase_timestamp AS purchase_timestamp,

    -- Variáveis temporais
    EXTRACT(YEAR FROM f.order_purchase_timestamp)::INTEGER
        AS purchase_year,

    EXTRACT(MONTH FROM f.order_purchase_timestamp)::INTEGER
        AS purchase_month,

    EXTRACT(ISODOW FROM f.order_purchase_timestamp)::INTEGER
        AS purchase_weekday,

    EXTRACT(HOUR FROM f.order_purchase_timestamp)::INTEGER
        AS purchase_hour,

    -- Informações do cliente
    c.customer_state,

    -- Informações dos itens
    COALESCE(i.total_items, 0) AS total_items,

    COALESCE(i.distinct_products, 0) AS distinct_products,

    COALESCE(i.distinct_sellers, 0) AS distinct_sellers,

    COALESCE(i.product_total, 0) AS product_total,

    COALESCE(i.freight_total, 0) AS freight_total,

    i.avg_product_weight_g,

    i.avg_product_length_cm,

    i.avg_product_height_cm,

    i.avg_product_width_cm,

    -- Informações dos pagamentos
    pa.payment_total AS payment_total,

    pa.payment_installments_max AS payment_installments_max,

    COALESCE(pa.payment_records, 0) AS payment_records,

    COALESCE(pa.payment_type_count, 0) AS payment_type_count,

    CASE
        WHEN pa.order_id IS NULL THEN 1
        ELSE 0
    END AS missing_payment,

    -- Variável-alvo
    CASE
        WHEN f.order_delivered_customer_date::DATE
             > f.order_estimated_delivery_date::DATE
        THEN 1
        ELSE 0
    END AS is_late

FROM gold.fact_orders f

LEFT JOIN gold.dim_customer c
    ON f.customer_key = c.customer_key

LEFT JOIN items_agg i
    ON f.order_id = i.order_id

LEFT JOIN payments_agg pa
    ON f.order_id = pa.order_id

WHERE f.order_status_key = (
    SELECT order_status_key
    FROM gold.dim_order_status
    WHERE order_status = 'delivered'
)

AND f.order_delivered_customer_date IS NOT NULL

AND f.order_estimated_delivery_date IS NOT NULL;


-- =====================================================
-- 4. VERIFICAÇÃO DO DATASET
-- =====================================================

SELECT
    COUNT(*) AS total_registros,

    COUNT(DISTINCT order_id) AS pedidos_distintos,

    COUNT(*) FILTER (
        WHERE is_late = 1
    ) AS pedidos_atrasados,

    COUNT(*) FILTER (
        WHERE is_late = 0
    ) AS pedidos_no_prazo,

    ROUND(
        AVG(is_late::NUMERIC) * 100,
        2
    ) AS percentual_atrasados,

    COUNT(*) FILTER (
        WHERE missing_payment = 1
    ) AS pedidos_sem_registro_pagamento

FROM ml.order_delay_dataset;
