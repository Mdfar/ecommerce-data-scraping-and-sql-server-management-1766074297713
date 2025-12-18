-- Create the database CREATE DATABASE EcommerceDB; GO

USE EcommerceDB; GO

-- Create table for scraped products CREATE TABLE ScrapedProducts ( Id INT PRIMARY KEY IDENTITY(1,1), SiteSource NVARCHAR(255), ProductName NVARCHAR(MAX), Price NVARCHAR(50), Availability NVARCHAR(100), ProductURL NVARCHAR(MAX), ScrapedDate DATETIME DEFAULT GETDATE() ); GO