import pyodbc import os from dotenv import load_dotenv

load_dotenv()

class SQLServerPipeline: def init(self): self.server = os.getenv('DB_SERVER') self.database = os.getenv('DB_NAME') self.username = os.getenv('DB_USER') self.password = os.getenv('DB_PASSWORD') self.conn = None self.cursor = None

def open_spider(self, spider):
    connection_string = f'DRIVER={{SQL Server}};SERVER={self.server};DATABASE={self.database};UID={self.username};PWD={self.password}'
    self.conn = pyodbc.connect(connection_string)
    self.cursor = self.conn.cursor()

def close_spider(self, spider):
    self.conn.close()

def process_item(self, item, spider):
    insert_query = """
        INSERT INTO ScrapedProducts (SiteSource, ProductName, Price, Availability, ProductURL)
        VALUES (?, ?, ?, ?, ?)
    """
    self.cursor.execute(insert_query, (
        item.get('site_source'),
        item.get('name'),
        item.get('price'),
        item.get('availability'),
        item.get('url')
    ))
    self.conn.commit()
    return item