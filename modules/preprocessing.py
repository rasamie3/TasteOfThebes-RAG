def record_to_text(record):
    # Convert restaurant JSON to searchable text
    resault = f"""
    Name: {record.get('english_name', '')} ({record.get('arabic_name', '')})
    Type: {record.get('type', '')}
    Address:{record.get('address', '')}
    Rating: {record.get('google_rating', 'N/A')}
    Phone: {record.get('phone', 'N/A')}
"""
    return resault


