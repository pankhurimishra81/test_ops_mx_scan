FROM python:3.8-slim-buster
ARG REVISION=unknown
LABEL org.opencontainers.image.source="https://github.com/pankhurimishra81/test_ops_mx_scan"
LABEL org.opencontainers.image.revision=$REVISION
WORKDIR /srv
ENV ADMIN_PASSWORD=demo-admin-not-real
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
EXPOSE 8080
CMD ["gunicorn", "-b", "0.0.0.0:8080", "app:app"]
