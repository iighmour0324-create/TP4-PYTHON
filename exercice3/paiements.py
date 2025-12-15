from abc import ABC, abstractmethod


# =============================
# Classe abstraite Paiement
# =============================
class Paiement(ABC):
    def __init__(self, montant: float):
        if montant <= 0:
            raise ValueError("Le montant doit être positif.")
        self._montant = montant   # attribut protégé

    @abstractmethod
    def payer(self) -> str:
        pass


# =============================
# Vérification simple de numéro de carte
# (version ultra simplifiée du Luhn)
# =============================
def verification_numero_carte(numero: str) -> bool:
    return numero.isdigit() and len(numero) in (13, 15, 16)


# =============================
# Classe CarteBancaire
# =============================
class CarteBancaire(Paiement):
    def __init__(self, montant: float, numero: str, cvv: str):
        super().__init__(montant)
        if not verification_numero_carte(numero):
            raise ValueError("Numéro de carte invalide.")
        if not (cvv.isdigit() and len(cvv) == 3):
            raise ValueError("CVV invalide.")
        
        self._numero = numero
        self._cvv = cvv

    def payer(self) -> str:
        return f"[Carte Bancaire] Paiement de {self._montant:.2f}€ effectué avec la carte se terminant par {self._numero[-4:]}"


# =============================
# Classe PayPal
# =============================
class PayPal(Paiement):
    def __init__(self, montant: float, email: str, token: str):
        super().__init__(montant)
        if "@" not in email:
            raise ValueError("E-mail PayPal invalide.")
        if len(token) < 6:
            raise ValueError("Token trop court.")

        self._email = email
        self._token = token

    def payer(self) -> str:
        return f"[PayPal] Paiement de {self._montant:.2f}€ validé via le compte {self._email}"


# =============================
# Classe Crypto
# =============================
class Crypto(Paiement):
    def __init__(self, montant: float, wallet_id: str, reseau: str):
        super().__init__(montant)
        if len(wallet_id) < 8:
            raise ValueError("Wallet ID invalide.")
        if reseau.upper() not in ("BTC", "ETH", "SOL", "BNB"):
            raise ValueError("Réseau crypto non supporté.")

        self._wallet_id = wallet_id
        self._reseau = reseau.upper()

    def payer(self) -> str:
        return f"[Crypto {self._reseau}] Paiement de {self._montant:.6f} validé depuis le wallet {self._wallet_id}"


# =============================
# Fonction polymorphe
# =============================
def traiter_paiements(liste):
    for paiement in liste:
        print(paiement.payer())   #  aucune condition if → polymorphisme pur



# Programme principal de test

if __name__ == "__main__":
    paiements = [
        CarteBancaire(120.50, "4539687654321234", "123"),
        CarteBancaire(75.00, "5500001234567890", "999"),

        PayPal(49.99, "alice@example.com", "APIKEY12345"),
        PayPal(10.00, "bob@gmail.com", "TOKENXYZ"),

        Crypto(0.0045, "1A2B3C4D5E6F", "BTC"),
        Crypto(0.12, "98ZYXWVU7654", "ETH")
    ]

    traiter_paiements(paiements)
