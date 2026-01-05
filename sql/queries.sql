-- View all events
SELECT * FROM customer_events;

-- Total customers
SELECT COUNT(DISTINCT customer_id) AS total_customers
FROM customer_events;

-- Total churned customers
SELECT COUNT(*) AS churned_customers
FROM customer_events
WHERE churn_flag = 1;

-- Churn by plan
SELECT plan, COUNT(*) AS churn_count
FROM customer_events
WHERE churn_flag = 1
GROUP BY plan;

-- Churn by region
SELECT region, COUNT(*) AS churn_count
FROM customer_events
WHERE churn_flag = 1
GROUP BY region;

--Churn percentage
SELECT 
    ROUND(
        (COUNT(CASE WHEN churn_flag = 1 THEN 1 END) * 100.0) 
        / COUNT(*),
        2
    ) AS churn_percentage
FROM customer_events;


