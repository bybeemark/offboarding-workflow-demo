import unittest
from main import validate_ticket

class TestTicketValidation(unittest.TestCase):

    def test_valid_ticket(self):
        ticket = {
            'ticket_id': 'test-001',
            'user_id': 'demo-user-001',
            'supervisor': 'Demo Supervisor',
            'department': 'Demo Department',
            'termination_authorized': True,
            'effective_at': '2026-11-08T10:00:00-07:00'
        }

        self.assertTrue(validate_ticket(ticket))
