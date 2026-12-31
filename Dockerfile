FROM vergoh/vnstat@sha256:2c456080ccd891fd4fee5e767e07d96dbbe7475889d0136aa42755f4965193b9
LABEL org.opencontainers.image.source="https://github.com/seanhq/vnstat-flow" org.opencontainers.image.title="vnStat Flow" org.opencontainers.image.description="Traffic dashboard with live kernel counter rates" org.opencontainers.image.authors="vnStat Flow contributors"
COPY dashboard.cgi sources.cgi live.cgi meadow.webp /var/www/localhost/htdocs/
