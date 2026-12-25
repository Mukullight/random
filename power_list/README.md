# The 1,000 most powerful people, December 2026

Living people ranked on four kinds of power, each scored 0 to 100: rule, force, money and minds.

- `index.html`: the searchable page
- `power_list_1000.csv`: the same list as a spreadsheet
- `data/`: the scored candidates, one text file per field, as `name|role|country|rule|force|money|minds`
- `build.py`: ranks the candidates and rebuilds the page and the CSV

To change a score, edit the file in `data/` and run `python3 build.py`.

The total is 50% of a person's strongest score, then 25%, 15% and 10% of the others. Net worth is from Forbes (25 December 2026, or 31 August 2026 below the top 600). The scores are estimates by Claude, an AI model made by Anthropic, whose leaders are on the list.
