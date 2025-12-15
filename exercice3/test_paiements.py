import unittest
from paiements import CarteBancaire, PayPal, Crypto


class TestPaiements(unittest.TestCase):

    def test_carte(self):
        p = CarteBancaire(50, "4539687654321234", "123")
        self.assertIn("50.00", p.payer())
        self.assertIn("[Carte Bancaire]", p.payer())

    def test_paypal(self):
        p = PayPal(20, "test@mail.com", "TOKEN99")
        self.assertIn("20.00", p.payer())
        self.assertIn("[PayPal]", p.payer())

    def test_crypto(self):
        p = Crypto(0.01, "ABCDEFGH12345", "BTC")
        self.assertIn("0.010000", p.payer())
        self.assertIn("[Crypto BTC]", p.payer())


if __name__ == "__main__":
    unittest.main()
