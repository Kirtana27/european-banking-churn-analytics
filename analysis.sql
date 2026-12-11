-- SQLite: customers table created by run_sql.py
SELECT COUNT(*) AS customers, SUM(Exited) AS churned, ROUND(100.0*AVG(Exited),2) AS churn_rate FROM customers;
SELECT Geography, COUNT(*) AS customers, SUM(Exited) AS churned, ROUND(100.0*AVG(Exited),2) AS churn_rate FROM customers GROUP BY Geography;
SELECT "Age group", COUNT(*) AS customers, ROUND(100.0*AVG(Exited),2) AS churn_rate FROM customers GROUP BY "Age group";
SELECT Activity, COUNT(*) AS customers, ROUND(100.0*AVG(Exited),2) AS churn_rate FROM customers GROUP BY Activity;
SELECT "Tenure group", COUNT(*) AS customers, ROUND(100.0*AVG(Exited),2) AS churn_rate FROM customers GROUP BY "Tenure group";
SELECT "Credit band", COUNT(*) AS customers, ROUND(100.0*AVG(Exited),2) AS churn_rate FROM customers GROUP BY "Credit band";
SELECT NumOfProducts, COUNT(*) AS customers, ROUND(100.0*AVG(Exited),2) AS churn_rate FROM customers GROUP BY NumOfProducts;
SELECT Gender, COUNT(*) AS customers, ROUND(100.0*AVG(Exited),2) AS churn_rate FROM customers GROUP BY Gender;
SELECT Geography, "Age group", COUNT(*) AS customers, ROUND(100.0*AVG(Exited),2) AS churn_rate FROM customers GROUP BY Geography,"Age group";
SELECT COUNT(*) AS high_value_customers, SUM(Exited) AS churned, ROUND(100.0*AVG(Exited),2) AS churn_rate, SUM(CASE WHEN Exited=1 THEN Balance ELSE 0 END) AS balance_exposure FROM customers WHERE "Balance segment"='High balance';
