from financial_intelligence_ai.ingestion.sec_client import SECClient

client = SECClient("Your Name your-email@example.com")

cik = client.get_cik("MSFT")
submissions = client.get_submissions(cik)

# print(cik)
# print(submissions["filings"]["recent"])

# filings = client.get_filings("MSFT", "10-Q", "2026-01-01", "2026-12-31")
# print(filings)

filings = client.get_filings("MSFT", "10-Q", "2026-01-01", "2026-12-31")
html = client.download_filing(filings[0])
print(html[:1000])