import re

def extract_evidence(chat):

    upi_pattern = r'\b[\w.-]+@[\w.-]+\b'
    phone_pattern = r'\b\d{10}\b'
    crypto_pattern = r'\b0x[a-fA-F0-9]{16,40}\b'
    url_pattern = r'https?://\S+'
    amount_pattern = r'\b\d{4,}\b|\b\d{1,3}(?:,\d{3})+\b'

    return {
        "UPI IDs": re.findall(upi_pattern, chat),
        "Phone Numbers": re.findall(phone_pattern, chat),
        "Crypto Wallets": re.findall(crypto_pattern, chat),
        "URLs": re.findall(url_pattern, chat),
        "Demanded Amounts": re.findall(amount_pattern, chat)
    }