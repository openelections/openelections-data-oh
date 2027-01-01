"""Sets the district of the State Representative and State Senate rows in
20061107__OH__general__precinct.csv, which had the congressional district.

gen06statewide.csv has one row per precinct (or part of a split precinct), with its congressional,
Ohio Senate and Ohio House districts and the candidates on its ballot.  The rows for an office are
in the same order as in that file: all Democrats, then all Republicans, then everyone else.  Nothing
is written unless every candidate, county, party, precinct and vote count matches.

Run from this directory: python3 2006legislative_districts.py
"""
import csv

SOURCE = 'gen06statewide.csv'
RESULTS = '20061107__OH__general__precinct.csv'

# office: (prefix of the candidate columns, district column)
OFFICES = {'State Representative': ('OH_REP', 'OH_HOUSE_DISTRICT'),
           'State Senate': ('OH_SEN', 'OH_SENATE_DISTRICT')}

PARTIES = {'_D': 'Democratic', '_R': 'Republican', '': 'Non-partisan'}


def source_rows(source, office):
    """Yields the results for the office, with the district of the office."""
    prefix, district = OFFICES[office]
    for suffix, party in PARTIES.items():
        for row in source:
            candidate = row[f'{prefix}{suffix}_NAME']
            votes = row[f'{prefix}{suffix}_COUNT']
            if candidate and votes:
                # The results file has a decimal in every district and vote count.
                yield {'candidate': candidate, 'county': row['COUNTY_NAME'],
                       'district': f'{int(row[district])}.0', 'office': office, 'party': party,
                       'precinct': row['STATE_PRECINCT_CODE'], 'votes': f'{int(votes)}.0'}


def main():
    with open(SOURCE, newline='') as f:
        source = list(csv.DictReader(f))
    with open(RESULTS, newline='') as f:
        reader = csv.DictReader(f)
        headers = reader.fieldnames
        results = list(reader)

    for office in OFFICES:
        old = [x for x in results if x['office'] == office]
        new = list(source_rows(source, office))
        if len(old) != len(new):
            raise SystemExit(f'{office}: {len(old)} rows in {RESULTS}, {len(new)} in {SOURCE}')
        changed = 0
        for old_row, new_row in zip(old, new):
            if {**old_row, 'district': new_row['district']} != new_row:
                raise SystemExit(f'{office}: {old_row} does not match {new_row}')
            changed += old_row['district'] != new_row['district']
            old_row['district'] = new_row['district']
        print(f'{office}: {changed} of {len(old)} districts changed')

    with open(RESULTS, 'w', newline='') as f:
        writer = csv.DictWriter(f, headers, lineterminator='\n')
        writer.writeheader()
        writer.writerows(results)


if __name__ == '__main__':
    main()
