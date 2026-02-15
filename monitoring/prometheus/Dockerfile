FROM prom/prometheus:v2.45.0
COPY prometheus.yml /etc/prometheus/prometheus.yml.template
COPY rules.yml /etc/prometheus/rules.yml
COPY file_sd /etc/prometheus/file_sd

# Install gettext removed - using sed instead
USER root

# Create entrypoint script
RUN echo '#!/bin/sh' > /bin/entrypoint.sh && \
    echo 'sed "s|\${GRAFANA_CLOUD_URL}|$GRAFANA_CLOUD_URL|g; s|\${GRAFANA_CLOUD_USER}|$GRAFANA_CLOUD_USER|g; s|\${GRAFANA_CLOUD_KEY}|$GRAFANA_CLOUD_KEY|g" /etc/prometheus/prometheus.yml.template > /etc/prometheus/prometheus.yml' >> /bin/entrypoint.sh && \
    echo 'exec /bin/prometheus "$@"' >> /bin/entrypoint.sh && \
    chmod +x /bin/entrypoint.sh

USER nobody
ENTRYPOINT ["/bin/entrypoint.sh"]
# Force rebuild 2025-12-17-02
RUN echo "Rebuilding Prometheus..."
CMD ["--config.file=/etc/prometheus/prometheus.yml", \
     "--storage.tsdb.path=/prometheus", \
     "--web.console.libraries=/usr/share/prometheus/console_libraries", \
     "--web.console.templates=/usr/share/prometheus/consoles"]
