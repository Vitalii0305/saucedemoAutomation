import os
from dotenv import load_dotenv

load_dotenv()

BASE_URL = os.getenv("BASE_URL", "https://mobilebanking-test.clickcredit.com.ua")
CUSTOMER_SERVICE = os.getenv("CUSTOMER_SERVICE", "http://10.16.0.107:8081")
CARD_SERVICE = os.getenv("CARD_SERVICE", "http://10.16.0.107:8082")
SCORING_SERVICE = os.getenv("SCORING_SERVICE", "http://10.16.0.107:8083")
BACK_ADMIN = os.getenv("BACK_ADMIN_SERVICE", "http://10.16.0.107")