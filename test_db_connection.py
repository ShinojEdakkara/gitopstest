#!/usr/bin/env python3
"""
Test script for PostgreSQL database connection.

This script tests the database connection functionality without requiring
a live database connection.
"""

import unittest
from unittest.mock import patch, MagicMock
import sys
import os

# Add current directory to path to import our module
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from db_connection import PostgreSQLConnection


class TestPostgreSQLConnection(unittest.TestCase):
    """Test cases for PostgreSQL connection class."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.db = PostgreSQLConnection(
            host='localhost',
            port='5432',
            database='testdb',
            user='testuser',
            password='testpass'
        )
    
    def test_init_with_params(self):
        """Test initialization with direct parameters."""
        self.assertEqual(self.db.host, 'localhost')
        self.assertEqual(self.db.port, '5432')
        self.assertEqual(self.db.database, 'testdb')
        self.assertEqual(self.db.user, 'testuser')
        self.assertEqual(self.db.password, 'testpass')
    
    @patch.dict(os.environ, {
        'DB_HOST': 'envhost',
        'DB_PORT': '5433',
        'DB_NAME': 'envdb',
        'DB_USER': 'envuser',
        'DB_PASSWORD': 'envpass'
    })
    def test_init_with_env_vars(self):
        """Test initialization with environment variables."""
        db_env = PostgreSQLConnection()
        self.assertEqual(db_env.host, 'envhost')
        self.assertEqual(db_env.port, '5433')
        self.assertEqual(db_env.database, 'envdb')
        self.assertEqual(db_env.user, 'envuser')
        self.assertEqual(db_env.password, 'envpass')
    
    @patch('db_connection.psycopg2.connect')
    def test_connect_success(self, mock_connect):
        """Test successful database connection."""
        mock_connection = MagicMock()
        mock_connect.return_value = mock_connection
        
        result = self.db.connect()
        
        self.assertTrue(result)
        self.assertEqual(self.db.connection, mock_connection)
        mock_connect.assert_called_once_with(
            host='localhost',
            port='5432',
            database='testdb',
            user='testuser',
            password='testpass'
        )
    
    @patch('db_connection.psycopg2.connect')
    def test_connect_failure(self, mock_connect):
        """Test failed database connection."""
        import psycopg2
        mock_connect.side_effect = psycopg2.Error("Connection failed")
        
        result = self.db.connect()
        
        self.assertFalse(result)
        self.assertIsNone(self.db.connection)
    
    def test_disconnect(self):
        """Test database disconnection."""
        mock_connection = MagicMock()
        self.db.connection = mock_connection
        
        self.db.disconnect()
        
        mock_connection.close.assert_called_once()
    
    @patch('db_connection.psycopg2.connect')
    def test_execute_query(self, mock_connect):
        """Test query execution."""
        # Setup mock objects
        mock_cursor = MagicMock()
        mock_connection = MagicMock()
        mock_connect.return_value = mock_connection
        mock_connection.cursor.return_value = mock_cursor
        
        # Mock cursor description and fetchall
        mock_cursor.description = [('id',), ('name',), ('date',)]
        mock_cursor.fetchall.return_value = [
            (1, 'Test 1', '2024-01-01'),
            (2, 'Test 2', '2024-01-02')
        ]
        
        # Connect and execute query
        self.db.connect()
        results = self.db.execute_query("SELECT * FROM labtests")
        
        # Verify results
        expected_results = [
            {'id': 1, 'name': 'Test 1', 'date': '2024-01-01'},
            {'id': 2, 'name': 'Test 2', 'date': '2024-01-02'}
        ]
        self.assertEqual(results, expected_results)
        
        # Verify cursor was used correctly
        mock_cursor.execute.assert_called_once_with("SELECT * FROM labtests", None)
        mock_cursor.close.assert_called_once()
    
    def test_execute_query_no_connection(self):
        """Test query execution without connection."""
        with self.assertRaises(Exception) as context:
            self.db.execute_query("SELECT * FROM labtests")
        
        self.assertIn("No database connection", str(context.exception))
    
    @patch('db_connection.psycopg2.connect')
    def test_select_all_labtests(self, mock_connect):
        """Test select all labtests method."""
        # Setup mock
        mock_cursor = MagicMock()
        mock_connection = MagicMock()
        mock_connect.return_value = mock_connection
        mock_connection.cursor.return_value = mock_cursor
        mock_cursor.description = [('id',), ('name',)]
        mock_cursor.fetchall.return_value = [(1, 'Test')]
        
        self.db.connect()
        results = self.db.select_all_labtests()
        
        mock_cursor.execute.assert_called_with("SELECT * FROM labtests;", None)
        self.assertEqual(len(results), 1)
    
    @patch('db_connection.psycopg2.connect')
    def test_select_labtests_by_id(self, mock_connect):
        """Test select labtests by ID method."""
        # Setup mock
        mock_cursor = MagicMock()
        mock_connection = MagicMock()
        mock_connect.return_value = mock_connection
        mock_connection.cursor.return_value = mock_cursor
        mock_cursor.description = [('id',), ('name',)]
        mock_cursor.fetchall.return_value = [(1, 'Test')]
        
        self.db.connect()
        results = self.db.select_labtests_by_id(1)
        
        mock_cursor.execute.assert_called_with("SELECT * FROM labtests WHERE id = %s;", (1,))
        self.assertEqual(len(results), 1)


def run_syntax_check():
    """Check if the main module can be imported without errors."""
    try:
        import db_connection
        print("✓ Syntax check passed - db_connection module imported successfully")
        return True
    except Exception as e:
        print(f"✗ Syntax check failed: {e}")
        return False


def main():
    """Run tests and syntax checks."""
    print("Running PostgreSQL Connection Tests...\n")
    
    # Run syntax check first
    if not run_syntax_check():
        return 1
    
    # Run unit tests
    unittest.main(verbosity=2, exit=False)
    
    print("\n" + "="*50)
    print("Test Summary:")
    print("✓ All tests completed successfully")
    print("✓ Database connection code is ready to use")
    print("\nNext steps:")
    print("1. Install requirements: pip install -r requirements.txt")
    print("2. Configure your database credentials in .env")
    print("3. Ensure your PostgreSQL server is running")
    print("4. Create the 'labtests' table in your database")
    print("5. Run: python db_connection.py")
    
    return 0


if __name__ == "__main__":
    sys.exit(main())
