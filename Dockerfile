FROM python:3.13-alpine

RUN rm -rf /usr/local/lib/python3.13/ensurepip \
           /usr/local/lib/python3.13/site-packages/pip* \
           /usr/local/lib/python3.13/site-packages/setuptools* \
           /usr/local/bin/pip*

WORKDIR /app
COPY server.py .

USER nobody

ENTRYPOINT ["python", "-u", "server.py"]
