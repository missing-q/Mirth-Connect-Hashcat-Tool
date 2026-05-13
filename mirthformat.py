# TODO: Add support for non-default digest parameters
# mirth connect uses default values of :
# digest.algorithm = PBKDF2WithHmacSHA256
# digest.saltsizeinbytes = 8
# digest.iterations = 600000
# digest.usepbe = 1
# digest.keysizeinbits = 256

#!/usr/bin/env python3
import argparse
import base64
from urllib3 import disable_warnings

disable_warnings()

def decrypt(hash):
	saltsize = 8
	iterations = 600000
	
	bytestring = hash.encode("ascii")
	bytes = base64.b64decode(bytestring)
	#print(bytes)
	saltbytes = bytes[:saltsize]
	passbytes = bytes[saltsize:]
	saltstr = base64.b64encode(saltbytes).decode("ascii")
	passstr = base64.b64encode(passbytes).decode("ascii")
	print(f"sha256:{iterations}:{saltstr}:{passstr}")
	
	
	

if __name__ == "__main__":
	parser = argparse.ArgumentParser(description="Tool for formatting Mirth Connect encrypted passwords into hashcat (mode 10900) format")
	parser.add_argument("-i", "--hash", required=True, help="Hash from database - e.g. u/+LBBOUnadiyFBsMOoIDPLbUR0rk59kEkPU17itdrVWA/kLMt3w+w==")
	args = parser.parse_args()
	decrypt(args.hash)
