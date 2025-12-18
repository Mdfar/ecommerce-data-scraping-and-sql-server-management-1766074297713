Ecommerce Scraper & SQL Server Integration

A professional-grade scraping pipeline built with Scrapy and Python, designed to extract product data and persist it into Microsoft SQL Server.

Architecture

Scrapy: Handles concurrent requests, retries, and HTML parsing.

SQL Server Pipeline: A custom Scrapy pipeline using pyodbc to map scraped items to database rows.

Environment Management: Secure handling of DB credentials via python-dotenv.

Setup

Database Setup:

Run the commands in setup_db.sql on your SQL Server instance to create the schema.

Installation:

Bash
pip install -r requirements.txt


Configuration:

Copy .env.example to .env.

Update the variables with your SQL Server connection string.

Customization:

Edit ecommerce_scraper/spiders/generic_spider.py with the CSS/XPath selectors for your specific target site.

Execution

Run the crawler with:

Bash
scrapy crawl ecommerce_spider

Data Output

Data is automatically normalized and inserted into the ScrapedProducts table for immediate use in BI dashboards or price monitoring tools.