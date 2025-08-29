#!/bin/bash

echo "========================================="
echo "Log Parser Script - Test Suite"
echo "========================================="
echo ""

# Colors for output
GREEN='\033[0;32m'
RED='\033[0;31m'
NC='\033[0m' # No Color

echo -e "${GREEN}Test 1: Basic functionality with sample.log${NC}"
echo "Command: python3 log_parser.py 44e74f84-c7b8-4955-ae28-3f5b55f56299 sample.log"
python3 log_parser.py 44e74f84-c7b8-4955-ae28-3f5b55f56299 sample.log
echo ""

echo -e "${GREEN}Test 2: Different agent ID${NC}"
echo "Command: python3 log_parser.py 55e85f95-d8c9-5066-bf39-4g6c66g67300 sample.log"
python3 log_parser.py 55e85f95-d8c9-5066-bf39-4g6c66g67300 sample.log
echo ""

echo -e "${GREEN}Test 3: Non-existent agent ID${NC}"
echo "Command: python3 log_parser.py non-existent-id sample.log"
python3 log_parser.py non-existent-id sample.log
echo ""

echo -e "${GREEN}Test 4: Creating and testing a custom log file${NC}"
# Create a test log file with various formats
cat > test_custom.log << 'EOF'
2025-08-16T12:00:00.000 [INFO] Starting process for agentInteraction_id: custom-test-id-999
2025-08-16T12:00:01.111 [DEBUG] Events sent INITIALIZATION_COMPLETE agentInteraction_id: custom-test-id-999
[2025-08-16 12:00:02.222] Events sent CACHE_WARMED for agentInteraction_id: custom-test-id-999
2025-08-16 12:00:03.333 ERROR Failed to process request
2025-08-16 12:00:04.444 INFO agentInteraction_id: custom-test-id-999 - Events sent ERROR_RECOVERED
2025-08-16T12:00:05.555Z Events sent PROCESS_COMPLETE | agentInteraction_id: custom-test-id-999
EOF

echo "Created test_custom.log with various log formats"
echo "Command: python3 log_parser.py custom-test-id-999 test_custom.log"
python3 log_parser.py custom-test-id-999 test_custom.log
echo ""

echo -e "${GREEN}Test 5: Verbose mode${NC}"
echo "Command: python3 log_parser.py 44e74f84-c7b8-4955-ae28-3f5b55f56299 sample.log -v | head -20"
python3 log_parser.py 44e74f84-c7b8-4955-ae28-3f5b55f56299 sample.log -v | head -20
echo ""

echo -e "${GREEN}Test 6: Count results${NC}"
echo "Command: python3 log_parser.py 44e74f84-c7b8-4955-ae28-3f5b55f56299 sample.log | wc -l"
echo -n "Number of events found: "
python3 log_parser.py 44e74f84-c7b8-4955-ae28-3f5b55f56299 sample.log | wc -l
echo ""

echo "========================================="
echo "All tests completed!"
echo "========================================="