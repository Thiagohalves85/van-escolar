#!/bin/bash

# =============================================================================
# Van Escolar - Script para Rodar Testes
# =============================================================================

set -e

GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m'

echo -e "${GREEN}╔════════════════════════════════════════════════════════╗${NC}"
echo -e "${GREEN}║     🧪 Van Escolar - Test Runner                      ║${NC}"
echo -e "${GREEN}╚════════════════════════════════════════════════════════╝${NC}"
echo ""

# Check if running from correct directory
if [ ! -f "requirements.txt" ]; then
    echo -e "${RED}Error: Please run this script from the python/ directory${NC}"
    exit 1
fi

# Install test dependencies if needed
if ! python -c "import pytest" 2>/dev/null; then
    echo -e "${YELLOW}Installing test dependencies...${NC}"
    pip install -r requirements-dev.txt
fi

# Run tests
echo -e "${GREEN}Running tests...${NC}"
echo ""

if [ "$1" == "--coverage" ]; then
    # Run with coverage report
    pytest tests/ -v --cov=app --cov-report=html --cov-report=term-missing
    echo ""
    echo -e "${GREEN}Coverage report generated at: htmlcov/index.html${NC}"
elif [ "$1" == "--fast" ]; then
    # Run without coverage (faster)
    pytest tests/ -v
elif [ "$1" == "--watch" ]; then
    # Run in watch mode (requires pytest-watch)
    if ! python -c "import ptw" 2>/dev/null; then
        pip install pytest-watch
    fi
    ptw
else
    # Default: run with basic coverage
    pytest tests/ -v --cov=app
fi

echo ""
echo -e "${GREEN}✅ Tests completed!${NC}"
