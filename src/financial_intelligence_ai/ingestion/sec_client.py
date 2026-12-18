import requests


class SECClient:
    def __init__(self, user_agent: str):
        self.session = requests.Session()
        self.session.headers.update({
            "User-Agent": user_agent
        })

    def get_cik(self, ticker: str) -> str:
        url = "https://www.sec.gov/files/company_tickers.json"

        response = self.session.get(url, timeout=30)
        response.raise_for_status()

        for company in response.json().values():
            if company["ticker"] == ticker.upper():
                return str(company["cik_str"]).zfill(10)

        raise ValueError(f"Ticker not found: {ticker}")

    def get_submissions(self, cik: str) -> dict:
        url = f"https://data.sec.gov/submissions/CIK{cik}.json"

        response = self.session.get(url, timeout=30)
        response.raise_for_status()

        return response.json()

    def get_filings(
        self,
        ticker: str,
        form: str = "10-Q",
        start_date: str | None = None,
        end_date: str | None = None,
    ) -> list[dict]:
        cik = self.get_cik(ticker)
        submissions = self.get_submissions(cik)["filings"]

        sources = [submissions["recent"]]

        # Fetch relevant historical submissions
        if start_date or end_date:
            for file in submissions["files"]:
                if start_date and file["filingTo"] < start_date:
                    continue

                url = f"https://data.sec.gov/submissions/{file['name']}"

                response = self.session.get(url, timeout=30)
                response.raise_for_status()

                sources.append(response.json())

        filings = []

        for source in sources:
            for i, filing_type in enumerate(source["form"]):
                if filing_type != form:
                    continue

                report_date = source["reportDate"][i]

                if not report_date:
                    continue

                if start_date and report_date < start_date:
                    continue

                if end_date and report_date > end_date:
                    continue

                filings.append({
                    "cik": cik,
                    "ticker": ticker.upper(),
                    "form": filing_type,
                    "filing_date": source["filingDate"][i],
                    "report_date": report_date,
                    "accession_number": source["accessionNumber"][i],
                    "primary_document": source["primaryDocument"][i],
                })

        return filings

    def get_filing_url(self, filing: dict) -> str:
        cik = filing["cik"]
        accession = filing["accession_number"].replace("-", "")
        document = filing["primary_document"]

        return (
            f"https://www.sec.gov/Archives/edgar/data/"
            f"{cik}/{accession}/{document}"
        )

    def download_filing(self, filing: dict) -> str:
        url = self.get_filing_url(filing)

        response = self.session.get(url, timeout=30)
        response.raise_for_status()

        return response.text