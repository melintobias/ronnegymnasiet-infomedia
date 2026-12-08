FROM python:3.15-slim

WORKDIR /usr/src/server

# Installerar paketen i requirements.txt när avbildningen byggs
COPY www/server/requirements.txt ./
RUN pip install --no-cache-dir --root-user-action=ignore -r requirements.txt
