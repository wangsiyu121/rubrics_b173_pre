#!/bin/bash
NAMESPACE="${1:-codebase_b173_app}"
docker build -t "$NAMESPACE" .