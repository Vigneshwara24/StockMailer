import requests

def get_latest_ipos():
    try:
        url = "https://www.nseindia.com/api/ipo-equity"
        headers = {"User-Agent": "Mozilla/5.0"}
        response = requests.get(url, headers=headers)
        data = response.json()
        ipos = data.get("ipoDetail", [])  # List of IPOs
        latest_ipos = []

        for ipo in ipos[:5]:  # Get top 5 recent IPOs
            latest_ipos.append(f"{ipo['companyName']} - Issue Price: ₹{ipo['issuePrice']} - Listing Date: {ipo['listingDate']}")

        return latest_ipos
    except:
        return ["No IPO data available today."]
