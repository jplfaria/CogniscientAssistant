#!/bin/bash
# remote-setup.sh
# Quick setup script for AI Co-Scientist on Argonne network machine
# Run this after cloning the repository

set -e  # Exit on error

echo "🚀 AI Co-Scientist Remote Machine Setup"
echo "========================================"
echo ""

# Colors for output
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m' # No Color

# Check Python version
echo -e "${YELLOW}Step 1/7: Checking Python version...${NC}"
PYTHON_VERSION=$(python3 --version 2>&1 | grep -oP '3\.\d+')
MAJOR=$(echo $PYTHON_VERSION | cut -d. -f1)
MINOR=$(echo $PYTHON_VERSION | cut -d. -f2)

if [ "$MAJOR" -eq 3 ] && [ "$MINOR" -ge 11 ]; then
    echo -e "${GREEN}✓ Python $PYTHON_VERSION found${NC}"
else
    echo -e "${RED}✗ Python 3.11+ required, found $PYTHON_VERSION${NC}"
    exit 1
fi

# Create virtual environment
echo -e "\n${YELLOW}Step 2/7: Creating virtual environment...${NC}"
if [ -d ".venv" ]; then
    echo -e "${YELLOW}⚠ .venv already exists, skipping creation${NC}"
else
    python3 -m venv .venv
    echo -e "${GREEN}✓ Virtual environment created${NC}"
fi

# Activate virtual environment
echo -e "\n${YELLOW}Step 3/7: Activating virtual environment...${NC}"
source .venv/bin/activate
echo -e "${GREEN}✓ Virtual environment activated${NC}"

# Upgrade pip
echo -e "\n${YELLOW}Step 4/7: Upgrading pip...${NC}"
pip install --upgrade pip --quiet
echo -e "${GREEN}✓ pip upgraded${NC}"

# Install dependencies
echo -e "\n${YELLOW}Step 5/7: Installing dependencies...${NC}"
echo "This may take 2-3 minutes..."
pip install -r requirements.txt --quiet
pip install -e ".[dev]" --quiet
echo -e "${GREEN}✓ Dependencies installed${NC}"

# Generate BAML client
echo -e "\n${YELLOW}Step 6/7: Generating BAML client...${NC}"
.venv/bin/baml-cli generate
echo -e "${GREEN}✓ BAML client generated${NC}"

# Run verification tests
echo -e "\n${YELLOW}Step 7/7: Running verification tests...${NC}"
echo "Testing core functionality..."
pytest tests/unit/test_task_queue.py -v -q --tb=short || {
    echo -e "${RED}✗ Tests failed, but you can still continue${NC}"
    echo -e "${YELLOW}⚠ Some tests may fail if Argo credentials are not configured${NC}"
}

# Setup complete
echo -e "\n${GREEN}================================${NC}"
echo -e "${GREEN}✓ Setup Complete!${NC}"
echo -e "${GREEN}================================${NC}"
echo ""
echo -e "${YELLOW}Next Steps:${NC}"
echo "1. Configure environment variables:"
echo "   cp .env.example .env"
echo "   # Edit .env with your Argo credentials"
echo ""
echo "2. Run the full test suite:"
echo "   pytest tests/unit/ -v"
echo ""
echo "3. Read the project handoff:"
echo "   cat PROJECT_HANDOFF.md"
echo ""
echo "4. Start the development loop:"
echo "   ./scripts/development/run-implementation-loop.sh"
echo ""
echo -e "${GREEN}Happy coding!${NC}"
echo ""
echo -e "${YELLOW}Pro Tip: On Argonne network, no VPN needed for Argo Gateway!${NC}"
