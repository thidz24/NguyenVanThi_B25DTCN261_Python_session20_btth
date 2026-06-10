import unittest
from main import calculate_total_revenue

class TestTicketRevenue(unittest.TestCase):

    def test_revenue_mixed_status(self):
        mock_tickets = [
            {"ticket_id": "T01", "price": 500.0, "status": "Booked"},
            {"ticket_id": "T02", "price": 300.0, "status": "Cancelled"},
            {"ticket_id": "T03", "price": 400.0, "status": "Booked"}
        ]
        expected_revenue = 900.0
        actual_revenue = calculate_total_revenue(mock_tickets)
        self.assertEqual(actual_revenue, expected_revenue)

    def test_revenue_empty_list(self):
        mock_tickets = []
        expected_revenue = 0.0
        actual_revenue = calculate_total_revenue(mock_tickets)
        self.assertEqual(actual_revenue, expected_revenue)

if __name__ == "__main__":
    unittest.main()