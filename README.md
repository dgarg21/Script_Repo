# Log Parser Script - Usage Guide

## How to Run the Script

### Basic Usage
```bash
python3 log_parser.py <agentinteractionid> <log_file>
```

### Examples

1. **Parse a log file for a specific agent interaction ID:**
```bash
python3 log_parser.py 44e74f84-c7b8-4955-ae28-3f5b55f56299 sample.log
```

2. **Run with verbose mode to see detailed information:**
```bash
python3 log_parser.py 44e74f84-c7b8-4955-ae28-3f5b55f56299 sample.log -v
```

3. **Get help information:**
```bash
python3 log_parser.py -h
```

## Testing the Script

### Quick Test with Sample Data

1. **Test with the provided sample log file:**
```bash
# This will find 4 events for this agent interaction ID
python3 log_parser.py 44e74f84-c7b8-4955-ae28-3f5b55f56299 sample.log
```

Expected output:
```
timestamp:2025-08-16 01:49:18.445 | agentInteraction_id: 44e74f84-c7b8-4955-ae28-3f5b55f56299 | Events sent PS_LOCK_CAPACITY
timestamp:2025-08-16 01:49:19.200 | agentInteraction_id: 44e74f84-c7b8-4955-ae28-3f5b55f56299 | Events sent DATA_SYNC_COMPLETE
timestamp:2025-08-16 01:49:19.400 | agentInteraction_id: 44e74f84-c7b8-4955-ae28-3f5b55f56299 | Events sent CACHE_REFRESH
timestamp:2025-08-16 01:49:19.600 | agentInteraction_id: 44e74f84-c7b8-4955-ae28-3f5b55f56299 | Events sent SHUTDOWN_COMPLETE
```

2. **Test with a different agent ID in the sample:**
```bash
# This will find 1 event for this agent interaction ID
python3 log_parser.py 55e85f95-d8c9-5066-bf39-4g6c66g67300 sample.log
```

Expected output:
```
timestamp:2025-08-16 01:49:19.002 | agentInteraction_id: 55e85f95-d8c9-5066-bf39-4g6c66g67300 | Events sent USER_LOGIN
```

3. **Test with a non-existent ID:**
```bash
python3 log_parser.py non-existent-id sample.log
```

Expected output:
```
No entries found for agent interaction ID: non-existent-id
```

### Testing with Your Own Log Files

1. **Create a test log file** (or use your existing logs):
```bash
# Example: If you have a log file called application.log
python3 log_parser.py <your-agent-id> application.log
```

2. **Test with different log formats** - The script supports various timestamp formats:
   - `2025-08-16 01:49:18.442` (standard format)
   - `2025-08-16T01:49:18.442` (ISO format)
   - `[2025-08-16 01:49:18.442]` (bracketed format)
   - `2025-08-16 01:49:18` (without milliseconds)

### Creating Test Log Files

You can create your own test log file with different formats:

```bash
# Create a new test log file
cat > test.log << 'EOF'
2025-08-16 10:30:15.123 INFO Processing agentInteraction_id: test-id-123 Events sent LOGIN_SUCCESS
2025-08-16 10:30:16.456 DEBUG agentInteraction_id: test-id-123 processing request
2025-08-16 10:30:17.789 INFO Events sent DATA_PROCESSED for agentInteraction_id: test-id-123
[2025-08-16 10:30:18.012] WARN agentInteraction_id: test-id-123 Events sent WARNING_THRESHOLD_REACHED
EOF

# Test with the new log file
python3 log_parser.py test-id-123 test.log
```

### Verbose Mode for Debugging

Use verbose mode to see what the script is doing:
```bash
python3 log_parser.py 44e74f84-c7b8-4955-ae28-3f5b55f56299 sample.log -v
```

This will show:
- Which lines contain matches
- What was extracted from each line
- Total number of entries found

## Common Use Cases

1. **Search in large log files:**
```bash
python3 log_parser.py <agent-id> /var/log/application.log
```

2. **Redirect output to a file:**
```bash
python3 log_parser.py <agent-id> application.log > results.txt
```

3. **Filter results further with grep:**
```bash
python3 log_parser.py <agent-id> application.log | grep "PS_LOCK_CAPACITY"
```

## Troubleshooting

1. **If the script doesn't find any results:**
   - Verify the agent interaction ID is correct
   - Check if the log file contains the expected format
   - Use verbose mode (-v) to see what's being searched

2. **If you get a "python3: command not found" error:**
   - Make sure Python 3 is installed: `which python3`
   - Try using just `python` instead of `python3`

3. **If you get a "permission denied" error:**
   - Make sure you have read permissions for the log file
   - Try: `chmod +r <log_file>`

## Script Features

- **Flexible timestamp parsing**: Handles multiple timestamp formats
- **Event extraction**: Identifies event names like PS_LOCK_CAPACITY, USER_LOGIN, etc.
- **Error handling**: Provides clear error messages for common issues
- **Verbose mode**: Helps with debugging and understanding what's being processed
- **Unicode support**: Handles log files with special characters