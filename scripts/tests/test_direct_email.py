from tools.verification_suite import VerificationSuite

verifier = VerificationSuite()
email = "Operations@sylvanlogistics.com.au"
print(f"Testing {email}...")
print(f"Result: {verifier.verify_smtp(email)}")
