#!/bin/sh
set -eu

address="127.0.0.1:7233"
namespace="default"

# The Compose healthcheck ensures the server is ready before this script runs.
if ! temporal operator namespace describe --address "$address" --namespace "$namespace" >/dev/null 2>&1; then
    temporal operator namespace create --address "$address" --namespace "$namespace" --retention 72h
fi
