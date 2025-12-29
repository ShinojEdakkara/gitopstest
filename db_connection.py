#!/usr/bin/env python3
"""
PostgreSQL Database Connection and Query Module

This module provides functionality to connect to a PostgreSQL database
and execute SELECT queries on the labtests table.
"""

import os
import psycopg2
from psycopg2 import sql
from typing import List, Dict, Any, Optional


class PostgreSQLConnection:
    """PostgreSQL database connection manager."""
    
    def __init__(self, host: str = None, port: str = None, 
                 database: str = None, user: str = None, password: str = None):
        """Initialize database connection parameters.
        
        Args:
            host: Database host (defaults to localhost)
            port: Database port (defaults to 5432)
            database: Database name
            user: Database user
            password: Database password
        """
        self.host = host or os.getenv('DB_HOST', 'localhost')
        self.port = port or os.getenv('DB_PORT', '5432')
        self.database = database or os.getenv('DB_NAME')
        self.user = user or os.getenv('DB_USER')
        self.password = password or os.getenv('DB_PASSWORD')
        self.connection = None
        
    def connect(self) -> bool:
        """Establish connection to PostgreSQL database.
        
        Returns:
            bool: True if connection successful, False otherwise
        """
        try:
            self.connection = psycopg2.connect(
                host=self.host,
                port=self.port,
                database=self.database,
                user=self.user,
                password=self.password
            )
            print(f"Successfully connected to PostgreSQL database: {self.database}")
            return True
        except psycopg2.Error as e:
            print(f"Error connecting to PostgreSQL database: {e}")
            return False
    
    def disconnect(self):
        """Close database connection."""
        if self.connection:
            self.connection.close()
            print("Database connection closed.")
    
    def execute_query(self, query: str, params: tuple = None) -> List[Dict[str, Any]]:
        """Execute a SELECT query and return results.
        
        Args:
            query: SQL SELECT query string
            params: Query parameters for parameterized queries
            
        Returns:
            List of dictionaries containing query results
        """
        if not self.connection:
            raise Exception("No database connection. Call connect() first.")
        
        try:
            cursor = self.connection.cursor()
            cursor.execute(query, params)
            
            # Get column names
            columns = [desc[0] for desc in cursor.description]
            
            # Fetch all results and convert to list of dictionaries
            results = []
            for row in cursor.fetchall():
                results.append(dict(zip(columns, row)))
            
            cursor.close()
            return results
            
        except psycopg2.Error as e:
            print(f"Error executing query: {e}")
            raise
    
    def select_all_labtests(self) -> List[Dict[str, Any]]:
        """Select all records from labtests table.
        
        Returns:
            List of dictionaries containing all labtest records
        """
        query = "SELECT * FROM labtests;"
        return self.execute_query(query)
    
    def select_labtests_by_id(self, test_id: int) -> List[Dict[str, Any]]:
        """Select labtest records by ID.
        
        Args:
            test_id: The ID of the test to retrieve
            
        Returns:
            List of dictionaries containing matching labtest records
        """
        query = "SELECT * FROM labtests WHERE id = %s;"
        return self.execute_query(query, (test_id,))
    
    def select_labtests_by_date_range(self, start_date: str, end_date: str) -> List[Dict[str, Any]]:
        """Select labtest records within a date range.
        
        Args:
            start_date: Start date in YYYY-MM-DD format
            end_date: End date in YYYY-MM-DD format
            
        Returns:
            List of dictionaries containing matching labtest records
        """
        query = """SELECT * FROM labtests 
                   WHERE test_date >= %s AND test_date <= %s
                   ORDER BY test_date;"""
        return self.execute_query(query, (start_date, end_date))
    
    def select_labtests_with_limit(self, limit: int = 10) -> List[Dict[str, Any]]:
        """Select limited number of labtest records.
        
        Args:
            limit: Maximum number of records to return
            
        Returns:
            List of dictionaries containing labtest records
        """
        query = "SELECT * FROM labtests ORDER BY id LIMIT %s;"
        return self.execute_query(query, (limit,))


def main():
    """Example usage of PostgreSQL connection."""
    # Initialize database connection
    db = PostgreSQLConnection()
    
    try:
        # Connect to database
        if not db.connect():
            return
        
        # Example 1: Select all labtests
        print("\n=== All Lab Tests ===")
        all_tests = db.select_all_labtests()
        for test in all_tests:
            print(test)
        
        # Example 2: Select specific labtest by ID
        print("\n=== Lab Test with ID 1 ===")
        test_by_id = db.select_labtests_by_id(1)
        for test in test_by_id:
            print(test)
        
        # Example 3: Select limited number of records
        print("\n=== First 5 Lab Tests ===")
        limited_tests = db.select_labtests_with_limit(5)
        for test in limited_tests:
            print(test)
        
        # Example 4: Custom query
        print("\n=== Custom Query Example ===")
        custom_query = "SELECT COUNT(*) as total_tests FROM labtests;"
        count_result = db.execute_query(custom_query)
        print(f"Total number of lab tests: {count_result[0]['total_tests']}")
        
    except Exception as e:
        print(f"Error: {e}")
    
    finally:
        # Always close the connection
        db.disconnect()


if __name__ == "__main__":
    main()
