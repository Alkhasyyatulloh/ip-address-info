import unittest
from ip_address_info import ip_info
class T(unittest.TestCase):
    def test_cidr(self):
        r = ip_info("192.168.1.0/24")
        self.assertEqual(r["usable_hosts"], 254); self.assertTrue(r["is_private"])
    def test_loopback(self): self.assertTrue(ip_info("127.0.0.1")["is_loopback"])
if __name__ == "__main__": unittest.main()
