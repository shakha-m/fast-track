from pathlib import Path
import requests
from bs4 import BeautifulSoup


def main():
    page = requests.get(
        "https://www.nyidanmark.dk/en-GB/Words-and-concepts/SIRI/Certified-companies"
    )

    soup = BeautifulSoup(page.content, "html.parser")
    container = soup.find(id="0EFA1B8EAD9B4EDDA4BAA785CF5DD1D2")
    table = container.find("table") if container else None
    rows = table.find_all("tr") if table else None

    if not rows:
        print("Couldn't find the source data")

        return

    rows.pop(0)

    lines = ["Company;CVR"]

    for row in rows:
        columns = row.find_all("td")
        column_one = columns[0]
        column_two = columns[1]

        lines.append(f"{column_one.text.strip()};{column_two.text.strip()}")

    Path("fast-track-companies.csv").write_text("\n".join(lines))


if __name__ == "__main__":
    main()
