"""Search 90 documented workflows from nine industries by problem, metric, owner or operating constraint."""
import argparse
import json
from pathlib import Path


def read(path):
    return json.loads(Path(path).read_text(encoding='utf-8'))


def valid(value):
    return isinstance(value, str) and bool(value.strip())


def require_fields(row, fields):
    if not isinstance(row, dict) or not all(valid(row.get(k)) for k in fields.split()):
        raise ValueError('Required text fields: ' + fields)


def search(data, industry='', query=''):
    if not isinstance(data, list) or not data:
        raise ValueError('Expected a nonempty array of workflows')
    seen = set()
    matches = []
    for row in data:
        if isinstance(row, dict) and 'source_url' not in row and 'url' in row:
            row = {**row, 'source_url': row['url']}
        require_fields(row, 'industry name source_url kpi owner problem solution requiredData safeguards')
        if row['source_url'] in seen or not row['source_url'].startswith('https://thinkingforward.ai/'):
            raise ValueError('Duplicate or invalid workflow URL')
        seen.add(row['source_url'])
        if industry.casefold() not in row['industry'].casefold():
            continue
        if query.casefold() in ' '.join(map(str, row.values())).casefold():
            matches.append(row)
    return matches


def assess(data, industry='', query='', as_json=False):
    matches = search(data, industry, query)
    if as_json:
        return json.dumps(matches, ensure_ascii=False, indent=2), True
    return '\n'.join(' · '.join(r[k] for k in ('industry', 'name', 'kpi', 'source_url'))
                     for r in matches) or 'No matching workflows', True


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input', nargs='?', default=Path(__file__).with_name('workflows.json'))
    parser.add_argument('--industry', default='')
    parser.add_argument('--query', default='')
    parser.add_argument('--json', action='store_true')
    args = parser.parse_args()
    try:
        report, passed = assess(read(args.input), args.industry, args.query, args.json)
    except (OSError, ValueError, TypeError) as error:
        parser.error(str(error))
    print(report)
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
