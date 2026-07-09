-- ============================================
-- Personal Finance Tracker Database Schema
-- ============================================

CREATE DATABASE IF NOT EXISTS personal_finance_tracker;

USE personal_finance_tracker;

CREATE TABLE IF NOT EXISTS transactions (
    id INT AUTO_INCREMENT PRIMARY KEY,
    type ENUM('Income', 'Expense') NOT NULL,
    category VARCHAR(100) NOT NULL,
    amount DECIMAL(10,2) NOT NULL,
    date DATE NOT NULL,
    description VARCHAR(255)
);