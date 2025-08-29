#!/usr/bin/env python3
"""
Log Parser Script
Parses log files to extract information for a specific agent interaction ID.

Usage: python log_parser.py <agentinteractionid> <log_file>

Output format: 
timestamp:<timestamp> | agentInteraction_id: <id> | Events sent <event_name>
"""

import sys
import re
from datetime import datetime
import argparse
from pathlib import Path


def parse_arguments():
    """Parse command-line arguments."""
    parser = argparse.ArgumentParser(
        description='Parse log files for specific agent interaction ID',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog='''
Example:
  python log_parser.py 44e74f84-c7b8-4955-ae28-3f5b55f56299 application.log
  
Output format:
  timestamp:2025-08-16 01:49:18.442 | agentInteraction_id: <id> | Events sent <event>
        '''
    )
    
    parser.add_argument(
        'agentinteractionid',
        help='The agent interaction ID to search for'
    )
    
    parser.add_argument(
        'log_file',
        help='Path to the log file to parse'
    )
    
    parser.add_argument(
        '-v', '--verbose',
        action='store_true',
        help='Enable verbose output'
    )
    
    return parser.parse_args()


def extract_timestamp(line):
    """Extract timestamp from log line."""
    # Common timestamp patterns
    patterns = [
        # ISO format: 2025-08-16T01:49:18.442
        r'(\d{4}-\d{2}-\d{2}[T\s]\d{2}:\d{2}:\d{2}\.\d{3})',
        # Standard format: 2025-08-16 01:49:18.442
        r'(\d{4}-\d{2}-\d{2}\s\d{2}:\d{2}:\d{2}\.\d{3})',
        # Without milliseconds: 2025-08-16 01:49:18
        r'(\d{4}-\d{2}-\d{2}\s\d{2}:\d{2}:\d{2})',
        # Brackets format: [2025-08-16 01:49:18.442]
        r'\[(\d{4}-\d{2}-\d{2}\s\d{2}:\d{2}:\d{2}(?:\.\d{3})?)\]',
    ]
    
    for pattern in patterns:
        match = re.search(pattern, line)
        if match:
            timestamp = match.group(1).replace('T', ' ')
            return timestamp
    
    return None


def extract_event(line):
    """Extract event information from log line."""
    # Look for common event patterns
    event_patterns = [
        # "Events sent PS_LOCK_CAPACITY"
        r'Events?\s+sent\s+([A-Z][A-Z_]+)',
        # "Event: PS_LOCK_CAPACITY"
        r'Event:\s*([A-Z][A-Z_]+)',
        # "event_type: PS_LOCK_CAPACITY"
        r'event_type:\s*([A-Z][A-Z_]+)',
        # "sending event PS_LOCK_CAPACITY"
        r'sending\s+event\s+([A-Z][A-Z_]+)',
    ]
    
    for pattern in event_patterns:
        match = re.search(pattern, line, re.IGNORECASE)
        if match:
            event_name = match.group(1)
            # Filter out common non-event patterns
            if event_name and not event_name.lower().startswith('agentinteraction'):
                return event_name
    
    return None


def parse_log_file(log_file_path, agent_interaction_id, verbose=False):
    """Parse log file and extract entries for the specified agent interaction ID."""
    results = []
    
    try:
        with open(log_file_path, 'r', encoding='utf-8', errors='ignore') as file:
            for line_num, line in enumerate(file, 1):
                # Check if line contains the agent interaction ID
                if agent_interaction_id in line:
                    if verbose:
                        print(f"Found match at line {line_num}")
                    
                    # Extract timestamp from the same line
                    timestamp = extract_timestamp(line)
                    
                    # Extract event from the same line
                    event = extract_event(line)
                    
                    # Only add to results if we have both timestamp and event
                    if timestamp and event:
                        entry = {
                            'timestamp': timestamp,
                            'event': event,
                            'agent_id': agent_interaction_id
                        }
                        results.append(entry)
                        if verbose:
                            print(f"  Extracted: timestamp={timestamp}, event={event}")
    
    except FileNotFoundError:
        print(f"Error: Log file '{log_file_path}' not found.", file=sys.stderr)
        sys.exit(1)
    except PermissionError:
        print(f"Error: Permission denied to read '{log_file_path}'.", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"Error reading log file: {e}", file=sys.stderr)
        sys.exit(1)
    
    return results


def format_output(entry):
    """Format a log entry for output."""
    timestamp = entry.get('timestamp', 'N/A')
    agent_id = entry.get('agent_id', 'N/A')
    event = entry.get('event', 'N/A')
    
    return f"timestamp:{timestamp} | agentInteraction_id: {agent_id} | Events sent {event}"


def main():
    """Main function."""
    args = parse_arguments()
    
    # Validate log file exists
    log_file_path = Path(args.log_file)
    if not log_file_path.exists():
        print(f"Error: Log file '{args.log_file}' does not exist.", file=sys.stderr)
        sys.exit(1)
    
    if args.verbose:
        print(f"Parsing log file: {args.log_file}")
        print(f"Searching for agent interaction ID: {args.agentinteractionid}")
        print("-" * 50)
    
    # Parse the log file
    results = parse_log_file(log_file_path, args.agentinteractionid, args.verbose)
    
    # Output results
    if results:
        for entry in results:
            print(format_output(entry))
    else:
        print(f"No entries found for agent interaction ID: {args.agentinteractionid}")
        if args.verbose:
            print("\nTip: Make sure the agent interaction ID is correct and the log file contains relevant entries.")
    
    if args.verbose:
        print(f"\nTotal entries found: {len(results)}")


if __name__ == "__main__":
    main()