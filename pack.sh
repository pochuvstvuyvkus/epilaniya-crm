#!/bin/sh
# Собирает архив для Dokploy (Drop): Dockerfile, nginx.conf, index.html
cd "$(dirname "$0")" && rm -f landing-dokploy.zip && zip -q -X landing-dokploy.zip Dockerfile nginx.conf index.html && unzip -l landing-dokploy.zip
