import json
import sys
from pathlib import Path

def transform_record(record):
    if not record or not isinstance(record, dict):
        return None
    
    try:
        # Only include basic fields to avoid errors
        result = {
            'DOI': '',
            'type': '',
            'title': [],
            'author': [],
            'issued': None,
            'published-online': None,
            'container-title': [],
            'volume': '',
            'issue': '',
            'page': '',
            'publisher': '',
            'publisher-location': '',
            'ISSN': [],
            'issn-type': [],
            'ISBN': [],
            'URL': '',
            'abstract': None,
            'license': [],
            'link': [],
            'alternative-id': [],
            'subject': [],
            'language': None,
            'funder': [],
            'institution': [],
            'edition-number': '',
            'event': None
        }
        
        # DOI
        if record.get('pub_ids'):
            for pid in record['pub_ids']:
                if isinstance(pid, dict) and pid.get('type') == 'doi':
                    result['DOI'] = pid.get('value', '')
                    if not result['URL']:
                        result['URL'] = pid.get('link', '')
                    break
        
        # Type
        if record.get('pubtype') and record['pubtype'].get('type'):
            result['type'] = record['pubtype']['type']
        
        # Title
        if record.get('titles'):
            for t in record['titles']:
                if isinstance(t, dict) and t.get('value'):
                    result['title'].append(t['value'])
        
        # Authors with ORCID
        if record.get('persons'):
            for person in record['persons']:
                if not isinstance(person, dict):
                    continue
                if person.get('type') == 'author':
                    author = {
                        'given': person.get('forename', '') or '',
                        'family': person.get('surname', '') or '',
                        'name': person.get('value', '') or '',
                        'sequence': 'first' if (person.get('position', 0) == 1) else 'additional',
                        'affiliation': [{'name': a.get('value', '')} if isinstance(a, dict) else str(a) for a in (person.get('affiliations') or [])],
                        'orcid': None
                    }
                    # Extract ORCID
                    if person.get('orcid_link'):
                        orcid_url = person['orcid_link']
                        if isinstance(orcid_url, str) and 'orcid.org/' in orcid_url:
                            author['orcid'] = orcid_url.split('orcid.org/')[-1]
                    result['author'].append(author)
        
        # Issued date
        if record.get('publication_year') and record['publication_year'].get('value'):
            result['issued'] = {'date-parts': [[record['publication_year']['value']]]}
        elif record.get('system_time') and record['system_time'].get('date_issued') and record['system_time']['date_issued'].get('timestamp'):
            timestamp = record['system_time']['date_issued']['timestamp']
            if timestamp:
                from datetime import datetime
                year = datetime.fromtimestamp(timestamp).year
                result['issued'] = {'date-parts': [[year]]}
        
        # URL if not set
        if not result.get('URL') and record.get('link'):
            result['URL'] = record['link']
        
        # Abstract
        if record.get('abstracts') and len(record['abstracts']) > 0:
            abs_data = record['abstracts'][0]
            if isinstance(abs_data, dict):
                result['abstract'] = abs_data.get('value')
        
        return result
    except Exception as e:
        sys.stderr.write(f"Error processing record: {e}\n")
        return None

# Process file
input_file = 'freidok_full_dump.jsonl'
output_file = 'out3.jsonl'

count = 0
error_count = 0

with open(input_file, 'r', encoding='utf-8') as infile, \
     open(output_file, 'w', encoding='utf-8') as outfile:
    
    for line in infile:
        count += 1
        if count % 10000 == 0:
            print(f"Processed {count} records...", file=sys.stderr)
        
        line = line.strip()
        if not line:
            continue
        
        try:
            record = json.loads(line)
            transformed = transform_record(record)
            if transformed:
                outfile.write(json.dumps(transformed) + '\n')
            else:
                error_count += 1
        except Exception as e:
            error_count += 1
            sys.stderr.write(f"Line {count}: {e}\n")

print(f"\nDone!", file=sys.stderr)
print(f"Processed: {count}", file=sys.stderr)
print(f"Output: $((count - error_count))", file=sys.stderr)
print(f"Errors: $error_count", file=sys.stderr)